#!/usr/bin/env python3
"""
Standalone zero-dependency verifier for qutrit stabilizer code certificates.

Uses Python 3 standard library only. For every JSON certificate, checks:
  1. Matrix dimensions len(H_X) == len(H_Z) == n - k, row length n, and
     all entries strictly in {'0', '1', '2'}.
  2. Exact GF(3)-symplectic commutativity: H_X H_Z^T - H_Z H_X^T == 0 (mod 3).
  3. Exact GF(3) rank: rank([H_X | H_Z]) == n - k.
  4. Explicit GF(9)-linearity over GF(9) = GF(3)[i] / (i^2 + 1): for every
     row (x, z), its i-scaled row ((-z) mod 3, x) lies in rowspace_{GF(3)}(H).
  5. Exact shift automorphism T(S) == S: gamma-constacyclic shift on the m
     blocks of length L (gamma in {1, 2, i, 2i}), scaling coordinate m*L by
     alpha for e == 1 (with alpha^L == gamma), and swapping coordinates m*L
     and m*L + 1 for e == 2 (with gamma == 1 and even L).
  6. Generator consistency: rebuilding the stabilizer span from generators_gf9
     yields the exact same GF(3) rowspace as [H_X | H_Z].
  7. Explicit weight-d qutrit logical Pauli witness (witness_x, witness_z):
     exact symplectic weight d, commutes mod 3 with every stabilizer row, and
     lies strictly outside rowspace_{GF(3)}(H).

Usage:
  python3 verify.py codes/
  python3 verify.py codes/qutrit_19_9_5.json
  python3 verify.py --selftest [codes/qutrit_20_10_5.json]
"""
import copy
import glob
import json
import os
import re
import sys


# Arithmetic tables for GF(9) = GF(3)[i] / (i^2 + 1), encoding a + b*i as a + 3*b.
GF9_ADD = [[0] * 9 for _ in range(9)]
GF9_MUL = [[0] * 9 for _ in range(9)]
for _x in range(9):
    _ax, _bx = _x % 3, _x // 3
    for _y in range(9):
        _ay, _by = _y % 3, _y // 3
        GF9_ADD[_x][_y] = ((_ax + _ay) % 3) + 3 * ((_bx + _by) % 3)
        GF9_MUL[_x][_y] = ((_ax * _ay - _bx * _by) % 3) + 3 * ((_ax * _by + _bx * _ay) % 3)

UNITARY_MAP = {"1": 1, "2": 2, "i": 3, "2i": 6}


def gf9_pow(base, exp):
    out = 1
    for _ in range(exp):
        out = GF9_MUL[out][base]
    return out


def parse_f3_row(row_str, n, label):
    if not isinstance(row_str, str) or len(row_str) != n:
        raise ValueError(f"{label} must be a string of length {n}")
    out = []
    for ch in row_str:
        if ch == "0":
            out.append(0)
        elif ch == "1":
            out.append(1)
        elif ch == "2":
            out.append(2)
        else:
            raise ValueError(f"{label} contains invalid GF(3) entry {ch!r}")
    return out


def parse_gf9_poly(poly_str, L, label):
    if not isinstance(poly_str, str) or len(poly_str) != L:
        raise ValueError(f"{label} must be a string of length {L}")
    out = []
    for ch in poly_str:
        if "0" <= ch <= "8":
            out.append(ord(ch) - ord("0"))
        else:
            raise ValueError(f"{label} contains invalid GF(9) digit {ch!r}")
    return out


def symp_inner_f3(ax, az, bx, bz):
    total = 0
    for j in range(len(ax)):
        total += ax[j] * bz[j] - az[j] * bx[j]
    return total % 3


def gf3_rref(rows):
    if not rows:
        return [], []
    mat = [[v % 3 for v in row] for row in rows]
    nrows = len(mat)
    ncols = len(mat[0])
    r = 0
    pivs = []
    for c in range(ncols):
        if r >= nrows:
            break
        piv = -1
        for i in range(r, nrows):
            if mat[i][c]:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            mat[r], mat[piv] = mat[piv], mat[r]
        if mat[r][c] == 2:
            mat[r] = [(2 * v) % 3 for v in mat[r]]
        piv_row = mat[r]
        for i in range(nrows):
            if i != r and mat[i][c]:
                fac = mat[i][c]
                row_i = mat[i]
                for j in range(c, ncols):
                    if piv_row[j]:
                        row_i[j] = (row_i[j] - fac * piv_row[j]) % 3
        pivs.append(c)
        r += 1
    return mat[:r], pivs


def in_gf3_span(vec, rref_rows, pivs):
    w = [v % 3 for v in vec]
    ncols = len(w)
    for idx, p in enumerate(pivs):
        fac = w[p]
        if fac:
            prow = rref_rows[idx]
            for j in range(p, ncols):
                if prow[j]:
                    w[j] = (w[j] - fac * prow[j]) % 3
    return all(v == 0 for v in w)


def shift_block_gf9(vec, L, steps, gam_val):
    steps %= L
    out = [0] * L
    for j in range(L):
        nj = j + steps
        if nj < L:
            out[nj] = vec[j]
        else:
            out[nj - L] = GF9_MUL[vec[j]][gam_val]
    return out


def apply_shift_T_f3(rx, rz, L, m, e, gam_val, alpha_val):
    v9 = [rx[j] + 3 * rz[j] for j in range(len(rx))]
    tv9 = []
    for b in range(m):
        tv9.extend(shift_block_gf9(v9[b * L:(b + 1) * L], L, 1, gam_val))
    if e == 1:
        tv9.append(GF9_MUL[v9[m * L]][alpha_val])
    elif e == 2:
        tv9.append(v9[m * L + 1])
        tv9.append(v9[m * L])
    tx = [v % 3 for v in tv9]
    tz = [v // 3 for v in tv9]
    return tx, tz


def rebuild_from_generators(n, L, m, e, gam_val, alpha_val, generators_gf9):
    rows = []
    for gi, gen in enumerate(generators_gf9):
        if not isinstance(gen, list) or len(gen) != m:
            raise ValueError(f"generator {gi} must have {m} blocks")
        blocks = [parse_gf9_poly(gen[b], L, f"generators_gf9[{gi}][{b}]") for b in range(m)]
        a_pow = 1
        for sh in range(L):
            row9 = []
            for b in range(m):
                row9.extend(shift_block_gf9(blocks[b], L, sh, gam_val))
            if gi == 0:
                if e == 1:
                    row9.append(a_pow)
                    a_pow = GF9_MUL[a_pow][alpha_val]
                elif e == 2:
                    row9.append(1 if (sh & 1) == 0 else 0)
                    row9.append(1 if (sh & 1) == 1 else 0)
            else:
                row9.extend([0] * e)
            if len(row9) != n:
                raise ValueError(f"rebuilt row length {len(row9)} != {n}")
            rx = [v % 3 for v in row9]
            rz = [v // 3 for v in row9]
            rows.append(rx + rz)
            rows.append([(-v) % 3 for v in rz] + rx)
    return gf3_rref(rows)


def verify_obj(obj):
    n = int(obj["n"])
    k = int(obj["k"])
    d = int(obj["d"])
    q = int(obj.get("q", 3))
    r = n - k

    if q != 3:
        raise ValueError(f"expected q=3, got q={q}")
    if r <= 0 or k < 0 or d < 1 or (r % 2) != 0:
        raise ValueError(f"invalid parameters [[{n},{k},{d}]]_3")

    hx_raw = obj["H_X"]
    hz_raw = obj["H_Z"]
    if not isinstance(hx_raw, list) or not isinstance(hz_raw, list):
        raise ValueError("H_X and H_Z must be lists")
    if len(hx_raw) != r or len(hz_raw) != r:
        raise ValueError(f"expected {r} stabilizer rows, got ({len(hx_raw)}, {len(hz_raw)})")

    hx = [parse_f3_row(hx_raw[i], n, f"H_X[{i}]") for i in range(r)]
    hz = [parse_f3_row(hz_raw[i], n, f"H_Z[{i}]") for i in range(r)]

    # 1. Exact GF(3)-symplectic commutativity: H_X H_Z^T - H_Z H_X^T == 0 (mod 3)
    for u in range(r):
        for v in range(u, r):
            if symp_inner_f3(hx[u], hz[u], hx[v], hz[v]) != 0:
                raise ValueError(f"stabilizer rows {u} and {v} do not commute mod 3")

    # 2. Exact GF(3) rank == n - k
    h_rows = [hx[i] + hz[i] for i in range(r)]
    h_rref, h_pivs = gf3_rref(h_rows)
    if len(h_pivs) != r:
        raise ValueError(f"GF(3) rank is {len(h_pivs)}, expected {r}")

    # 3. Explicit GF(9)-linearity: i * (x + i*z) = (-z mod 3) + i*x in rowspace_{GF(3)}(H)
    for i in range(r):
        ix = [(-v) % 3 for v in hz[i]]
        iz = hx[i]
        if not in_gf3_span(ix + iz, h_rref, h_pivs):
            raise ValueError(f"row {i} fails GF(9)-linearity (i-closure)")

    # 4. Exact shift automorphism T(S) == S
    L = int(obj["L"])
    m = int(obj["m"])
    e = int(obj["e"])
    gamma_str = obj["gamma"]
    alpha_str = obj.get("alpha")
    ngen = int(obj["ngen"])
    gens = obj["generators_gf9"]

    if m * L + e != n:
        raise ValueError(f"m*L + e = {m}*{L} + {e} != {n}")
    if e not in (0, 1, 2):
        raise ValueError(f"unsupported border e={e}")
    if gamma_str not in UNITARY_MAP:
        raise ValueError(f"unsupported shift gamma={gamma_str!r}")
    gam_val = UNITARY_MAP[gamma_str]

    alpha_val = None
    if e == 0:
        if alpha_str is not None:
            raise ValueError(f"e=0 requires alpha=null, got {alpha_str!r}")
    elif e == 1:
        if alpha_str not in UNITARY_MAP:
            raise ValueError(f"e=1 requires unitary alpha in {{1,2,i,2i}}, got {alpha_str!r}")
        alpha_val = UNITARY_MAP[alpha_str]
        if gf9_pow(alpha_val, L) != gam_val:
            raise ValueError(f"border eigenvalue condition alpha^L == gamma failed ({alpha_str}^{L} != {gamma_str})")
    elif e == 2:
        if alpha_str is not None:
            raise ValueError(f"e=2 requires alpha=null, got {alpha_str!r}")
        if gamma_str != "1" or (L % 2) != 0:
            raise ValueError("e=2 requires cyclic shift gamma='1' and even L")

    if not isinstance(gens, list) or len(gens) != ngen:
        raise ValueError(f"len(generators_gf9) != ngen={ngen}")

    for i in range(r):
        tx, tz = apply_shift_T_f3(hx[i], hz[i], L, m, e, gam_val, alpha_val)
        if not in_gf3_span(tx + tz, h_rref, h_pivs):
            raise ValueError(f"row {i} fails shift automorphism T(S) == S")

    # 5. Algebraic generator rebuild matches exact GF(3) rowspace of [H_X | H_Z]
    gen_rref, gen_pivs = rebuild_from_generators(n, L, m, e, gam_val, alpha_val, gens)
    if len(gen_pivs) != r or gen_pivs != h_pivs or gen_rref != h_rref:
        raise ValueError(f"rebuilt generator rowspace does not match [H_X | H_Z] (rank {len(gen_pivs)} vs {r})")

    # 6. Explicit weight-d qutrit logical Pauli witness
    wx = parse_f3_row(obj["witness_x"], n, "witness_x")
    wz = parse_f3_row(obj["witness_z"], n, "witness_z")
    wwt = int(obj["witness_weight"])
    actual_wt = sum(1 for j in range(n) if wx[j] or wz[j])
    if actual_wt != d or wwt != d:
        raise ValueError(f"witness weight {actual_wt} (field {wwt}) != d={d}")
    for u in range(r):
        if symp_inner_f3(wx, wz, hx[u], hz[u]) != 0:
            raise ValueError(f"witness fails to commute mod 3 with stabilizer row {u}")
    if in_gf3_span(wx + wz, h_rref, h_pivs):
        raise ValueError("witness lies inside stabilizer group S (not a logical operator)")

    return n, k, d, r


def verify_code(path):
    with open(path, "r", encoding="utf-8") as f:
        obj = json.load(f)
    return verify_obj(obj)


def _expect_fail(name, obj, substr):
    try:
        verify_obj(obj)
    except ValueError as exc:
        msg = str(exc)
        if substr not in msg:
            raise AssertionError(f"selftest {name}: expected {substr!r} in {msg!r}")
        print(f"[SELFTEST PASS] {name:26s} -> rejected ({msg})")
        return
    raise AssertionError(f"selftest {name}: tampered input unexpectedly passed!")


def run_selftests(sample_path):
    with open(sample_path, "r", encoding="utf-8") as f:
        base = json.load(f)
    verify_obj(base)
    print(f"[SELFTEST PASS] {'baseline_valid':26s} -> accepted ({os.path.basename(sample_path)})")

    # 1. Corrupted entry ('3' in H_X)
    t1 = copy.deepcopy(base)
    t1["H_X"][0] = "3" + t1["H_X"][0][1:]
    _expect_fail("corrupted_entry", t1, "invalid GF(3) entry")

    # 2. Non-commuting row in H_X
    t2 = copy.deepcopy(base)
    n = t2["n"]
    # Flip a coordinate of row 0 in H_X so it fails to commute with some row
    found_nc = False
    for pos in range(n):
        cand = copy.deepcopy(t2)
        c = cand["H_X"][0][pos]
        nc = "1" if c == "0" else ("2" if c == "1" else "0")
        cand["H_X"][0] = cand["H_X"][0][:pos] + nc + cand["H_X"][0][pos + 1:]
        try:
            verify_obj(cand)
        except ValueError as exc:
            if "do not commute" in str(exc):
                _expect_fail("non_commuting_row", cand, "do not commute")
                found_nc = True
                break
    if not found_nc:
        raise AssertionError("could not construct non-commuting mutation")

    # 3. Wrong rank (duplicate stabilizer row)
    t3 = copy.deepcopy(base)
    t3["H_X"][-1] = t3["H_X"][0]
    t3["H_Z"][-1] = t3["H_Z"][0]
    _expect_fail("wrong_rank", t3, "GF(3) rank")

    # 4. Broken GF(9)-linearity (valid commuting full-rank F_3 CSS code that is NOT i-closed)
    t4 = {
        "n": 4, "k": 2, "d": 2, "q": 3, "pure": True,
        "L": 4, "m": 1, "e": 0, "gamma": "1", "alpha": None, "ngen": 1,
        "generators_gf9": [["1110"]],
        "H_X": ["1110", "0120"],
        "H_Z": ["0000", "0000"],
        "witness_x": "1001", "witness_z": "0000", "witness_weight": 2,
    }
    _expect_fail("broken_gf9_linearity", t4, "GF(9)-linearity")

    # 5. Wrong shift automorphism (change gamma to break T(S) == S)
    t5 = copy.deepcopy(base)
    if t5["e"] == 0:
        t5["gamma"] = "2" if t5["gamma"] == "1" else "1"
        _expect_fail("wrong_shift", t5, "shift automorphism")
    else:
        # e == 1: flip alpha to break alpha^L == gamma
        t5["alpha"] = "2" if t5["alpha"] != "2" else "1"
        _expect_fail("wrong_shift", t5, "alpha^L == gamma")

    # 6. Corrupted generator polynomial
    t6 = copy.deepcopy(base)
    g0 = t6["generators_gf9"][0][0]
    ng0 = ("1" if g0[0] == "0" else "0") + g0[1:]
    t6["generators_gf9"][0][0] = ng0
    _expect_fail("corrupted_generator", t6, "rebuilt generator rowspace")

    # 7. Witness lying strictly inside stabilizer group S
    t7 = copy.deepcopy(base)
    sx = t7["H_X"][0]
    sz = t7["H_Z"][0]
    swt = sum(1 for a, b in zip(sx, sz) if a != "0" or b != "0")
    t7["witness_x"] = sx
    t7["witness_z"] = sz
    t7["witness_weight"] = swt
    t7["d"] = swt
    _expect_fail("witness_inside_S", t7, "lies inside stabilizer group S")

    # 8. Witness failing to commute with stabilizer rows
    t8 = copy.deepcopy(base)
    found_wnc = False
    for pos in range(n):
        if t8["witness_x"][pos] != "0" or t8["witness_z"][pos] != "0":
            cand = copy.deepcopy(t8)
            cur = cand["witness_x"][pos]
            nxt = "1" if cur == "0" else ("2" if cur == "1" else "0")
            cand["witness_x"] = cand["witness_x"][:pos] + nxt + cand["witness_x"][pos + 1:]
            if cand["witness_x"][pos] == "0" and cand["witness_z"][pos] == "0":
                continue
            try:
                verify_obj(cand)
            except ValueError as exc:
                if "witness fails to commute" in str(exc):
                    _expect_fail("witness_non_commuting", cand, "witness fails to commute")
                    found_wnc = True
                    break
    if not found_wnc:
        raise AssertionError("could not construct non-commuting witness mutation")

    print("\nSELFTEST SUMMARY: 9/9 PASS (1 positive + 8 negative checks)")


def _sort_key(path):
    m = re.search(r"qutrit_(\d+)_(\d+)_(\d+)\.json$", os.path.basename(path))
    if m:
        return (0, int(m.group(1)), int(m.group(2)), int(m.group(3)), path)
    return (1, 0, 0, 0, path)


def collect_paths(args):
    if not args:
        args = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "codes")]
    paths = []
    for arg in args:
        if os.path.isdir(arg):
            paths.extend(sorted(glob.glob(os.path.join(arg, "*.json")), key=_sort_key))
        else:
            paths.append(arg)
    return paths


def main(argv):
    args = argv[1:]
    if args and args[0] == "--selftest":
        paths = collect_paths(args[1:])
        if not paths:
            print("ERROR: no code JSON file found for selftest.", file=sys.stderr)
            return 1
        # Prefer an e=0 code so wrong_shift tests T(S) == S directly, plus test an e=1 code if present
        e0_path = None
        for p in paths:
            with open(p, "r", encoding="utf-8") as f:
                if json.load(f).get("e") == 0:
                    e0_path = p
                    break
        run_selftests(e0_path or paths[0])
        return 0

    paths = collect_paths(args)
    if not paths:
        print("ERROR: no code JSON files found.", file=sys.stderr)
        return 1

    passed = 0
    failed = 0
    for path in paths:
        name = os.path.basename(path)
        try:
            n, k, d, r = verify_code(path)
            passed += 1
            print(f"[PASS {passed:2d}/{len(paths)}] {name:24s} [[{n:2d}, {k:2d}, {d:2d}]]_3  rank={r:2d}  comm=0  GF9=OK  T(S)=S  gen=OK  wit=wt-{d}")
        except Exception as exc:
            failed += 1
            print(f"[FAIL] {name}: {exc}", file=sys.stderr)

    print(f"\nSUMMARY: {passed}/{len(paths)} PASS, {failed} FAIL")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
