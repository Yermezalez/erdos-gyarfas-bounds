# Improved Upper Bounds for Power-of-Two-Cycle-Free Graphs (Erdős Problem #64)

Verified constructions improving the upper bounds on minimum-order graphs avoiding cycles of length $2^m$ ($m \ge 2$):

| File | Target | Order $n$ | Edges $m$ | Degrees | Forbidden Cycles Proven Absent |
|---|---|---:|---:|---|---|
| `graph_f5_370_cubic.txt` | Cubic $f(5)$ | **370** *(was 450)* | 555 | 3-regular | $\{C_4, C_8, C_{16}, C_{17}, \dots, C_{32}\}$ |
| `graph_g5_345.txt` | General $\delta \ge 3$, $g(5)$ | **345** *(was 450)* | 525 | $[3, 4]$ (`d4 = 15`) | $\{C_4, C_8, C_{16}, C_{17}, \dots, C_{32}\}$ |
| `graph_g4_72.txt` | General $\delta \ge 3$, $g(4)$ | **72** *(was 78)* | 111 | $[3, 4]$ (`d4 = 6`) | $\{C_4, C_8, C_9, \dots, C_{16}\}$ |
| `graph_g4_73.txt` | General $\delta \ge 3$, $g(4)$ | **73** *(was 78)* | 111 | $[3, 4]$ (`d4 = 3`) | $\{C_4, C_8, C_9, \dots, C_{16}\}$ |

*(Erdős Problem #64 itself remains open: the $k=4$ graphs contain $C_{32}$ and the $k=5$ graphs contain $C_{64}$.)*

## Independent Verification (Zero Dependencies)

Requires only standard Python 3 (~0.2s runtime):

```bash
python3 verify_erdos64_records.py
sha256sum -c SHA256SUMS.txt
```

## Method Summary

* **Cubic $f(5) \le 370$:** Expansion of the 30-vertex Tutte–Coxeter graph (bipartite, girth 8, 90 eight-cycles, 72 ten-cycles) using 20 copies of the 15-vertex cubic gadget $H_{15}$ and 10 copies of the 7-vertex cubic gadget $H_7$. Every 8-cycle lifts to length $\ge 33$, every 10-cycle to $\ge 40$, and every $\ge 12$-cycle to $\ge 36$.
* **8-vertex 2-boost gadget $H_8^*$ & $g(4) \le 72, g(5) \le 345$:** Adding a single internal degree-4 vertex yields a $\{C_4, C_8\}$-free 3-port gadget $H_8^*$ with port-to-port path-length sets $[4..8], [4..8], [3..8]$. Expanding Petersen with `6 H8* + 3 H7 + 1 T3` gives $n=72$ (`3 H8* + 7 H7` gives $n=73$); expanding Tutte–Coxeter with `15 H15 + 15 H8*` gives $n=345$.

## Attribution & Methodology

The graph constructions, SAT encodings (CaDiCaL via PySAT), mathematical proofs, and standalone verification script were developed using **Gemini (Google)** in a human-directed research session. All four final graphs and proofs are independently verified with zero external dependencies by `verify_erdos64_records.py`.

