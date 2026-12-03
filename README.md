# Improved Upper Bounds for Power-of-Two-Cycle-Free Graphs (Erdős Problem #64)

> **Full v1.0 Release & Extended Preprint Archive (including $k = 6$):**  
> The complete, citable v1.0 dataset (`erdos64_zenodo_v1.0.zip`)—which extends these $k \in \{4, 5\}$ constructions to **$f(6) \le 8{,}716$** (purely cubic) and **$g(6) \le 8{,}671$** (general $\delta \ge 3$, reducing the published $32{,}640$ bound by $3.74\times$–$3.76\times$), adds exact $\mathrm{TC}(30)$ optimality proofs and structural obstructions, and ships a blind 3-edge-cut verifier—is permanently archived on Zenodo:  
> **DOI:** [https://doi.org/10.5281/zenodo.24640784](https://doi.org/10.5281/zenodo.24640784)  
>
> *Notation & Priority Note:* The 8-vertex $\Delta = 4$ 3-port gadget denoted $H_8^*$ in this repository's `PROOF.md` is isomorphic to $G_{8,4}$ (`graph6`: `GCQbeW`) in the full preprint and Zenodo v1.0 archive. For $f(5) \le 370$, Maria Olsen's October 2026 repository ([mcolsen/erdos-gyarfas](https://github.com/mcolsen/erdos-gyarfas)) independently documents the $370$-vertex cubic bound under the same Tutte–Coxeter framework; `graph_f5_370_cubic.txt` here is an independent, non-isomorphic $370$-vertex construction matching that bound.

---

## Verified Constructive Bounds in This Repository ($k \in \{4, 5\}$)

This repository preserves the original $k \in \{4, 5\}$ witness files (including the low-defect `n = 73`, `d4 = 3` witness), self-contained window-calculus write-up (`PROOF.md`), SHA-256 manifest, and standalone Python 3 verifier:

| File | Target | Order $n$ | Edges $m$ | Degrees | Forbidden Cycles Proven Absent |
|---|---|---:|---:|---|---|
| `graph_f5_370_cubic.txt` | Purely cubic $f(5)$ *(independent witness)* | **370** *(published: 450; matches Olsen 2026)* | 555 | 3-regular | $\{C_4, C_8, C_{16}, C_{17}, \dots, C_{32}\}$ |
| `graph_g5_345.txt` | General $\delta \ge 3$, $g(5)$ | **345** *(published: 450)* | 525 | $[3, 4]$ (`d4 = 15`) | $\{C_4, C_8, C_{16}, C_{17}, \dots, C_{32}\}$ |
| `graph_g4_72.txt` | General $\delta \ge 3$, $g(4)$ | **72** *(published: 78)* | 111 | $[3, 4]$ (`d4 = 6`) | $\{C_4, C_8, C_9, \dots, C_{16}\}$ |
| `graph_g4_73.txt` | General $\delta \ge 3$, $g(4)$ | **73** *(published: 78)* | 111 | $[3, 4]$ (`d4 = 3`) | $\{C_4, C_8, C_9, \dots, C_{16}\}$ |

### Additional $k = 6$ Witnesses (Zenodo v1.0 Archive)

| Artifact (in `erdos64_zenodo_v1.0.zip`) | Target | Order $n$ | Edges $m$ | Degrees | Construction |
|---|---|---:|---:|---|---|
| `graphs/f6_cubic_n8716.json` | Purely cubic $f(6)$ | **8,716** *(published: 32,640)* | 13,074 | 3-regular | $547\,H_{15} + 73\,H_7$ on Sextet $S(31)$ |
| `graphs/g6_general_n8671.json` | General $\delta \ge 3$, $g(6)$ | **8,671** *(published: 32,640)* | 13,028 | $[3, 4]$ (`d4 = 43`) | $536\,H_{15} + 43\,G_{8,4} + 41\,H_7$ on Sextet $S(31)$ |

*(Scope note: Erdős Problem #64 itself remains open; these results establish finite constructive upper bounds on $f(k)$ and $g(k)$.)*

---

## Independent Verification (Zero Dependencies)

For the four $k \in \{4, 5\}$ graphs in this repository, run with any standard Python 3 installation (< 0.5s runtime, audited directly against realized inter-gadget edges):

```bash
python3 verify_erdos64_records.py
sha256sum -c SHA256SUMS.txt
