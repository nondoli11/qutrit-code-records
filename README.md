# qutrit-code-records

40 pure qutrit stabilizer codes `[[n, k, d]]_3` (`19 <= n <= 84`, `5 <= d <= 11`) improving lower bounds in Markus Grassl's `codetables.de` qutrit table (`q = 9`) as checked live on 2026-12-08.

Under standard propagation rules up to the `codetables.de` qutrit table limit `n <= 100`, these 40 pure codes strictly improve `83` cells of the live `codetables.de` table (`19 <= n <= 85`, `5 <= d <= 11`). Every improved cell was queried individually at `https://www.codetables.de/QECC/QECC.php?q=9&n=<n>&k=<k>` on 2026-12-08 and satisfies `d_lb_live < d_new <= d_ub_live`.

## Optimal closures

Two of the 40 direct codes meet the live upper bound (`d_new = d_ub_live`), closing two open cells in `codetables.de/QECC?q=9` that were last modified on 2008-01-23:

- **`[[19, 9, 5]]_3`** ([`codes/qutrit_19_9_5.json`](codes/qutrit_19_9_5.json), **Set A, new**): raises `[4, 5]` to optimal `5`. Bordered negacyclic `GF(9)`-linear code (`m=3, L=6, e=1, gamma=2, alpha=i, ngen=1`), independently proved without symmetry assumptions.
- **`[[20, 10, 5]]_3`** ([`codes/qutrit_20_10_5.json`](codes/qutrit_20_10_5.json), **Set B, independent rediscovery**): raises `[4, 5]` to optimal `5`. Quasi-twisted `i`-constacyclic `GF(9)`-linear code (`m=4, L=5, e=0, gamma=i, ngen=1`), independently constructed and proved here; K. Hashimoto (`ramuza0113-sketch/qecc-codetables-2026`, v1.0.0, 2026-11-24) published a certificate for `[[20, 10, 5]]_3` earlier.

## Comparison with 2024-2026 preprints and public releases

All `83` live-improved cells were cross-checked against recent 2024-2026 arXiv preprints and public GitHub/Zenodo releases reporting stabilizer code improvements:

- K. Hashimoto, `ramuza0113-sketch/qecc-codetables-2026` / Zenodo `10.5281/zenodo.24513985` (v1.0.0-v1.2.1, Nov 2026; covers `q in {2, 3, 4, 5, 7, 8}`; its `q = 3` codes include `[[20, 10, 5]]_3`, `[[40, 14, 9]]_3`, `[[42, 22, 7]]_3`, and `[[49, 25, 8]]_3`)
- `omar7550/stabilizer-codetables-records` (`q3/`, 2026-12-07; publishes `[[28, 8, 8]]_3`, `[[29, 8, 8]]_3`, `[[31, 9, 8]]_3`, `[[35, 17, 7]]_3`, `[[36, 14, 8]]_3`, `[[37, 14, 8]]_3`, `[[42, 22, 7]]_3`, and `[[43, 22, 7]]_3`)
- T. Bag, H. Q. Dinh, and D. Panario, `arXiv:2412.13613v3` (updated Nov 2026; nonbinary quasi-twisted quantum codes, also citing K. Abdukhalikov, A. S. Dzhumadil'daev, and S. Ling, *Discrete Math.* 349(6):115004, 2026 for `[[30, 3, 10]]_3`) and Z. Zhang, Z. Li, and L. Xing, *Int. J. Theor. Phys.* 65(3):84 (2026, Table 2 entries cited via `omar7550` for `[[30, 3, 10]]_3` and `[[36, 13, 8]]_3`)
- L. Lu, R. Yang, Y. Liu, Q. Fu, and G. Guo, `arXiv:2607.12242v3` (updated Oct 2026; includes `q = 3` extended cyclic codes `[[80, 64, 6]]_3`, `[[92, 78, 5]]_3`, etc.)
- M. Cao and K. Zhou, `arXiv:2606.14253v1` (Jun 2026; matrix-product quantum codes and qLRCs over `GF(q^2)`)
- M. F. Ezerman, M. Grassl, S. Ling, F. Ozbudak, and B. Ozkaya, `arXiv:2405.15057v2` / *IEEE Trans. Inf. Theory* 71(1):499-517 (2025)
- L. Lu, R. Xu, R. Yang, and Q. Fu, `arXiv:2610.36700v1` (Oct 2026; binary `q = 2` only) and M. Girard, `arXiv:2611.08744v2` (Nov 2026; binary `q = 2` only)
- Other public releases checked with no `q = 3` quantum improvements: `Hugo-Polloli/codetables-records-2026` (Dec 2026), `arhancanli/quantavane-records` (`records.csv`; `q in {2, 5, 7, 8}`), and `joangorting/qecc-f16-hermitian-codes` (Dec 2026; `q = 4` only)

This splits the `83` live-improved cells in `IMPROVEMENTS.csv` into two disjoint sets:

- **Set A (`68` cells, `32` direct codes, including the new optimal closure `[[19, 9, 5]]_3`):** strictly above live `codetables.de` and not matched or implied by any of the checked open-access sources listed above (under extension, subcode, and pure puncturing).
- **Set B (`15` cells, `8` direct codes, including the independent rediscovery `[[20, 10, 5]]_3`):** strictly above live `codetables.de`, but matched or implied by one or more of the checked sources above:
  - `ramuza0113-sketch/qecc-codetables-2026` (Hashimoto 2026): `[[20, 10, 5]]_3`, `[[40, 14, 9]]_3`, `[[42, 22, 7]]_3` (+ `(43, 22)`), and `[[49, 25, 8]]_3` (+ `(50, 25)`).
  - `omar7550/stabilizer-codetables-records` (`q3/`, 2026-12-07): `[[28, 8, 8]]_3` (+ `(29, 8)`), `[[31, 9, 8]]_3`, `[[35, 17, 7]]_3`, `[[36, 14, 8]]_3` (+ `(37, 14)`), and `[[42, 22, 7]]_3` (+ `(43, 22)`, overlapping Hashimoto).
  - `arXiv:2412.13613v3` / ADL 2026 / Zhang-Li-Xing IJTP 2026 Table 2: three 1-step propagated subcodes `(30, 3)` at `d = 10` (from Set A `[[30, 4, 10]]_3`), `(36, 13)` at `d = 8` (from `[[36, 14, 8]]_3`), and `(52, 27)` at `d = 8` (from Set A `[[52, 28, 8]]_3`).

This comparison reflects only the public open-access sources located and checked as of 2026-12-08 and cannot exclude paywalled articles without public tables (not inspected: Zhang, Li, and Xing *Int. J. Theor. Phys.* 65(3):84 Table 1; *IEICE Trans. Fundamentals* E108-A(2) 2025; Delhoum et al., *Finite Fields Appl.* 102906; and 2026 *IEEE Trans. Inf. Theory* articles), unpublished submissions, or unindexed constructions.

## Conventions and file format

Each certificate `codes/qutrit_<n>_<k>_<d>.json` specifies a Hermitian self-orthogonal `GF(9)`-linear code of length `n` and `GF(9)`-dimension `r_9 = (n - k) / 2`, corresponding to an `[[n, k, d]]_3` qutrit stabilizer code with `r = n - k = 2 * r_9` parity-check rows over `GF(3)`.

Field and symplectic conventions:

- `GF(9) = GF(3)[i] / (i^2 + 1)`, where `i^2 = 2 = -1 (mod 3)`.
- Elements `x + z*i` (`x, z in GF(3)`) are encoded as digits `x + 3*z in {0, 1, ..., 8}` in `generators_gf9`, and as `GF(3)` pairs `(x, z)` in `H_X`, `H_Z`, `witness_x`, and `witness_z`.
- Hermitian conjugation is `conj(x + z*i) = (x + z*i)^3 = x + 2*z*i (mod 3)`.
- Scalar multiplication by `i` maps `(x, z)` to `((-z) mod 3, x)`. Since the Hermitian inner product satisfies `<u, v>_H = -<i*u, v>_symp - i*<u, v>_symp (mod 3)` for `<(x, z), (x', z')>_symp = sum_j (x_j z'_j - z_j x'_j) mod 3`, an `i`-closed `GF(3)`-subspace `S` is symplectic self-orthogonal (`H_X H_Z^T - H_Z H_X^T = 0 mod 3`) if and only if the corresponding `GF(9)`-linear code is Hermitian self-orthogonal.
- `H_X` and `H_Z` are lists of `n - k` strings of length `n` over `{'0', '1', '2'}`; character `j` (`0 <= j < n`) corresponds to qutrit `j`.
- `generators_gf9` lists `ngen` generators (`1` or `2`), each given as `m` strings of length `L` over digits `'0'..'8'` representing polynomials of degree `< L` in `GF(9)[x] / (x^L - gamma)` (character `j` is the coefficient of `x^j`), where `gamma in {"1", "2", "i", "2i"}` is unitary (`gamma * conj(gamma) = 1`).
- Block qutrits occupy indices `0 .. m*L - 1` (`m` blocks of length `L`, `m*L + e = n`).
  - For `e = 0`, `alpha` is `null` and the shift automorphism `T` applies one `gamma`-constacyclic shift `v(x) -> x * v(x) mod (x^L - gamma)` to each block.
  - For `e = 1`, `alpha in {"1", "2", "i", "2i"}` satisfies `alpha^L = gamma` in `GF(9)`. Generator 0 at shift step `s` (`0 <= s < L`) carries border entry `alpha^s` at qutrit `m*L` (generator 1, when `ngen = 2`, carries `0` at `m*L`), and `T` multiplies qutrit `m*L` by `alpha`.
  - For `e = 2`, `gamma = "1"`, `L` is even, and `alpha` is `null`. Generator 0 at shift step `s` carries `(1, 0)` for even `s` and `(0, 1)` for odd `s` at qutrits `(m*L, m*L + 1)`, and `T` swaps qutrits `m*L` and `m*L + 1`.

## Propagation rules

`IMPROVEMENTS.csv` records all `83` live-improved cells (`n <= 100`, the maximum length in `codetables.de/QECC?q=9`) derived from the 40 pure direct codes using Ketkar, Klappenecker, Kumar, and Sarvepalli (*IEEE Trans. Inf. Theory* 52(11):4892-4914, 2006, Lemmas 69-71; `arXiv:quant-ph/0508070v2`, Lemmas 73-75):

1. Pure puncturing: a pure `[[n, k, d]]_3` code (`d >= 2`, `n - k >= 2`) gives a pure `[[n - 1, k + 1, d - 1]]_3` code.
2. Subcode: a pure `[[n, k, d]]_3` code (`k >= 1`) gives a pure `[[n, k - 1, d]]_3` code (and any `[[n, k, d]]_3` code with `k >= 2` gives `[[n, k - 1, d]]_3`).
3. Extension: any `[[n, k, d]]_3` code with `k >= 1` gives an (impure) `[[n + 1, k, d]]_3` code.

All `43` propagated cells in `IMPROVEMENTS.csv` are 1-step derivations (`puncture(1)`, `subcode(1)`, or `extend(1)`) from the 40 pure direct codes.

## Method and distance certification

Candidates were searched over Hermitian self-orthogonal `GF(9)`-linear quasi-cyclic, `gamma`-constacyclic quasi-twisted (`gamma in {2, i, 2i}`), and bordered (`e in {1, 2}`) codes, pre-filtered by `GF(9)` information-set decoding (ISD), and then certified to exact minimum distance `d`:

- Lower bound (`d_pure >= d`): exact lossless shift-quotient meet-in-the-middle search over `S^perp` (using the unitary shift automorphism `T(S) = S` and `GF(9)`-linearity to fix a canonical anchor qutrit with scalar `1`, plus explicit enumeration of all `9^e - 1` nonzero border-only operators), verifying zero nonzero elements of `S^perp` of symplectic weight `<= d - 1` (so every code is pure with zero degenerate hits).
- Upper bound (`d_min <= d`): each JSON includes an explicit weight-`d` qutrit logical Pauli operator `(witness_x, witness_z)` commuting mod 3 with all stabilizer rows and lying outside `S`.
- Independent zero-symmetry cross-checks: `23` of the 40 codes (`zero_sym_crosscheck: true`), including both optimal closures and codes up to `n = 84` and `d = 9`, were independently proved to full distance `d` by a separate `GF(3)`-symplectic meet-in-the-middle verifier operating directly on `[H_X | H_Z]`, without assuming shift symmetry or `GF(9)`-linearity.

## Verification

Run the zero-dependency Python 3 standard-library verifier:

```sh
python3 verify.py codes/
```

Run the built-in positive and negative self-tests (testing corrupted entries, non-commuting rows, deficient rank, broken `GF(9)`-linearity, invalid shift automorphism, corrupted generators, witness inside `S`, and non-commuting witness):

```sh
python3 verify.py --selftest codes/
```

For each of the 40 JSON files, `verify.py` independently checks all algebraic properties and the weight-`d` upper-bound witness (note that `verify.py` does not re-run the exhaustive minimum-distance lower-bound search over `S^perp`, which is documented in the preceding section):

1. Matrix dimensions `len(H_X) == len(H_Z) == n - k`, row length `n`, and entries strictly in `{'0', '1', '2'}`.
2. Symplectic commutativity `H_X H_Z^T - H_Z H_X^T = 0 (mod 3)`.
3. Exact `GF(3)` rank `rank([H_X | H_Z]) == n - k`.
4. Explicit `GF(9)`-linearity: `((-z) mod 3, x)` lies in `rowspace_{GF(3)}(H)` for every row `(x, z)`.
5. Exact shift automorphism `T(S) == S` (matching `gamma`, `e`, and `alpha` with `alpha^L = gamma` for `e = 1`).
6. Consistency between `generators_gf9` and `[H_X | H_Z]` by rebuilding the `GF(3)` stabilizer rowspace from the generator polynomials.
7. Explicit weight-`d` qutrit logical witness: exact symplectic weight `d`, commutes mod 3 with every stabilizer row, and lies strictly outside `rowspace_{GF(3)}(H)`.

Checksums for all repository files are in `SHA256SUMS`:

```sh
sha256sum -c SHA256SUMS
```

## Direct codes (40 pure codes, checked live 2026-12-08)

| Code | Live `codetables.de` | Status | Structure (`m, L, e, gamma, alpha, ngen`) | Zero-sym CPU | File |
| --- | --- | --- | --- | --- | --- |
| `[[19, 9, 5]]_3` | `[4, 5]` | Set A (optimal closed, new) | `m=3, L=6, e=1, g=2, a=i, ng=1` | yes | [`qutrit_19_9_5.json`](codes/qutrit_19_9_5.json) |
| `[[20, 10, 5]]_3` | `[4, 5]` | Set B (optimal closed; Hashimoto2026) | `m=4, L=5, e=0, g=i, a=-, ng=1` | yes | [`qutrit_20_10_5.json`](codes/qutrit_20_10_5.json) |
| `[[24, 2, 9]]_3` | `[8, 10]` | Set A | `m=2, L=12, e=0, g=1, a=-, ng=1` | yes | [`qutrit_24_2_9.json`](codes/qutrit_24_2_9.json) |
| `[[25, 3, 9]]_3` | `[8, 10]` | Set A | `m=2, L=12, e=1, g=1, a=2, ng=1` | yes | [`qutrit_25_3_9.json`](codes/qutrit_25_3_9.json) |
| `[[28, 8, 8]]_3` | `[7, 10]` | Set B (omar7550-2026) | `m=2, L=14, e=0, g=1, a=-, ng=1` | yes | [`qutrit_28_8_8.json`](codes/qutrit_28_8_8.json) |
| `[[30, 4, 10]]_3` | `[9, 12]` | Set A | `m=2, L=15, e=0, g=2, a=-, ng=1` | no | [`qutrit_30_4_10.json`](codes/qutrit_30_4_10.json) |
| `[[31, 7, 9]]_3` | `[8, 11]` | Set A | `m=2, L=15, e=1, g=1, a=1, ng=1` | yes | [`qutrit_31_7_9.json`](codes/qutrit_31_7_9.json) |
| `[[31, 9, 8]]_3` | `[7, 11]` | Set B (omar7550-2026) | `m=2, L=15, e=1, g=1, a=1, ng=1` | yes | [`qutrit_31_9_8.json`](codes/qutrit_31_9_8.json) |
| `[[32, 2, 11]]_3` | `[10, 14]` | Set A | `m=2, L=16, e=0, g=1, a=-, ng=1` | no | [`qutrit_32_2_11.json`](codes/qutrit_32_2_11.json) |
| `[[35, 17, 7]]_3` | `[6, 9]` | Set B (omar7550-2026) | `m=2, L=17, e=1, g=1, a=1, ng=1` | yes | [`qutrit_35_17_7.json`](codes/qutrit_35_17_7.json) |
| `[[36, 4, 11]]_3` | `[10, 15]` | Set A | `m=2, L=18, e=0, g=1, a=-, ng=1` | no | [`qutrit_36_4_11.json`](codes/qutrit_36_4_11.json) |
| `[[36, 14, 8]]_3` | `[7, 11]` | Set B (omar7550-2026) | `m=3, L=12, e=0, g=2, a=-, ng=1` | no | [`qutrit_36_14_8.json`](codes/qutrit_36_14_8.json) |
| `[[37, 15, 8]]_3` | `[7, 11]` | Set A | `m=3, L=12, e=1, g=1, a=2, ng=1` | yes | [`qutrit_37_15_8.json`](codes/qutrit_37_15_8.json) |
| `[[40, 14, 9]]_3` | `[8, 12]` | Set B (Hashimoto2026) | `m=2, L=20, e=0, g=1, a=-, ng=1` | no | [`qutrit_40_14_9.json`](codes/qutrit_40_14_9.json) |
| `[[41, 11, 10]]_3` | `[9, 14]` | Set A | `m=4, L=10, e=1, g=2, a=i, ng=2` | no | [`qutrit_41_11_10.json`](codes/qutrit_41_11_10.json) |
| `[[42, 22, 7]]_3` | `[6, 9]` | Set B (Hashimoto2026; omar7550-2026) | `m=3, L=14, e=0, g=1, a=-, ng=1` | yes | [`qutrit_42_22_7.json`](codes/qutrit_42_22_7.json) |
| `[[43, 23, 7]]_3` | `[6, 9]` | Set A | `m=3, L=14, e=1, g=1, a=1, ng=1` | yes | [`qutrit_43_23_7.json`](codes/qutrit_43_23_7.json) |
| `[[45, 15, 10]]_3` | `[9, 14]` | Set A | `m=3, L=15, e=0, g=2, a=-, ng=1` | no | [`qutrit_45_15_10.json`](codes/qutrit_45_15_10.json) |
| `[[45, 19, 9]]_3` | `[8, 12]` | Set A | `m=3, L=15, e=0, g=1, a=-, ng=1` | no | [`qutrit_45_19_9.json`](codes/qutrit_45_19_9.json) |
| `[[46, 16, 10]]_3` | `[9, 14]` | Set A | `m=3, L=15, e=1, g=i, a=2i, ng=1` | no | [`qutrit_46_16_10.json`](codes/qutrit_46_16_10.json) |
| `[[46, 18, 9]]_3` | `[8, 13]` | Set A | `m=3, L=15, e=1, g=1, a=1, ng=1` | no | [`qutrit_46_18_9.json`](codes/qutrit_46_18_9.json) |
| `[[48, 18, 10]]_3` | `[9, 14]` | Set A | `m=3, L=16, e=0, g=1, a=-, ng=1` | no | [`qutrit_48_18_10.json`](codes/qutrit_48_18_10.json) |
| `[[48, 20, 9]]_3` | `[8, 13]` | Set A | `m=3, L=16, e=0, g=1, a=-, ng=1` | no | [`qutrit_48_20_9.json`](codes/qutrit_48_20_9.json) |
| `[[48, 28, 7]]_3` | `[6, 9]` | Set A | `m=3, L=16, e=0, g=1, a=-, ng=1` | yes | [`qutrit_48_28_7.json`](codes/qutrit_48_28_7.json) |
| `[[49, 19, 10]]_3` | `[9, 14]` | Set A | `m=3, L=16, e=1, g=1, a=i, ng=1` | no | [`qutrit_49_19_10.json`](codes/qutrit_49_19_10.json) |
| `[[49, 21, 9]]_3` | `[8, 13]` | Set A | `m=3, L=16, e=1, g=1, a=1, ng=1` | no | [`qutrit_49_21_9.json`](codes/qutrit_49_21_9.json) |
| `[[49, 25, 8]]_3` | `[7, 11]` | Set B (Hashimoto2026) | `m=4, L=12, e=1, g=1, a=1, ng=1` | no | [`qutrit_49_25_8.json`](codes/qutrit_49_25_8.json) |
| `[[49, 29, 7]]_3` | `[6, 9]` | Set A | `m=3, L=16, e=1, g=1, a=1, ng=1` | yes | [`qutrit_49_29_7.json`](codes/qutrit_49_29_7.json) |
| `[[50, 22, 9]]_3` | `[8, 13]` | Set A | `m=3, L=16, e=2, g=1, a=-, ng=1` | yes | [`qutrit_50_22_9.json`](codes/qutrit_50_22_9.json) |
| `[[50, 26, 8]]_3` | `[7, 11]` | Set A | `m=3, L=16, e=2, g=1, a=-, ng=1` | yes | [`qutrit_50_26_8.json`](codes/qutrit_50_26_8.json) |
| `[[52, 28, 8]]_3` | `[7, 11]` | Set A | `m=4, L=13, e=0, g=2, a=-, ng=1` | no | [`qutrit_52_28_8.json`](codes/qutrit_52_28_8.json) |
| `[[56, 28, 9]]_3` | `[8, 13]` | Set A | `m=4, L=14, e=0, g=1, a=-, ng=1` | no | [`qutrit_56_28_9.json`](codes/qutrit_56_28_9.json) |
| `[[56, 32, 8]]_3` | `[7, 11]` | Set A | `m=2, L=28, e=0, g=2, a=-, ng=1` | yes | [`qutrit_56_32_8.json`](codes/qutrit_56_32_8.json) |
| `[[57, 29, 9]]_3` | `[8, 13]` | Set A | `m=4, L=14, e=1, g=2, a=i, ng=1` | yes | [`qutrit_57_29_9.json`](codes/qutrit_57_29_9.json) |
| `[[75, 49, 8]]_3` | `[7, 11]` | Set A | `m=5, L=15, e=0, g=i, a=-, ng=1` | yes | [`qutrit_75_49_8.json`](codes/qutrit_75_49_8.json) |
| `[[75, 57, 6]]_3` | `[5, 8]` | Set A | `m=5, L=15, e=0, g=2i, a=-, ng=1` | yes | [`qutrit_75_57_6.json`](codes/qutrit_75_57_6.json) |
| `[[76, 58, 6]]_3` | `[5, 8]` | Set A | `m=4, L=19, e=0, g=2, a=-, ng=1` | yes | [`qutrit_76_58_6.json`](codes/qutrit_76_58_6.json) |
| `[[78, 52, 8]]_3` | `[7, 11]` | Set A | `m=3, L=26, e=0, g=i, a=-, ng=1` | yes | [`qutrit_78_52_8.json`](codes/qutrit_78_52_8.json) |
| `[[78, 60, 6]]_3` | `[5, 8]` | Set A | `m=3, L=26, e=0, g=i, a=-, ng=1` | yes | [`qutrit_78_60_6.json`](codes/qutrit_78_60_6.json) |
| `[[84, 66, 6]]_3` | `[5, 7]` | Set A | `m=3, L=28, e=0, g=2, a=-, ng=1` | yes | [`qutrit_84_66_6.json`](codes/qutrit_84_66_6.json) |
