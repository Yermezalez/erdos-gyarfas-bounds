# Improved Upper Bounds for Power-of-Two-Cycle-Free Graphs (Erdős Problem #64)

## 1. Introduction & Summary of Results

The Erdős–Gyárfás conjecture (Erdős Problem #64) asks whether every finite simple graph with minimum degree $\delta(G) \ge 3$ contains a cycle of length $2^m$ for some integer $m \ge 2$. Following the notation of Exoo and Garcia (2026), let:

* $f(k)$ denote the minimum number of vertices in a connected **3-regular (cubic)** graph containing no cycle of length $2^m$ for $2 \le m \le k$, and
* $g(k)$ denote the corresponding minimum number of vertices over all connected simple graphs with **minimum degree $\delta(G) \ge 3$**.

Previously, the smallest published upper-bound constructions gave $f(4) \le 78$ and $f(5) \le 450$ (Exoo; with the orientation of the $n=450$ construction repaired and $g(3) = f(3) = 24$ proved exact by Garcia, arXiv:2609.04686, Sep 2026), with no smaller constructions known for general $\delta(G) \ge 3$ graphs.

We establish three explicit improvements, summarized below. *(Scope note: these are finite upper-bound improvements only and do not resolve Erdős Problem #64; our $k=4$ graphs contain $C_{32}$ and our $k=5$ graphs contain $C_{64}$.)*

| Target | Previous Bound | New Upper Bound | Improvement | Construction | File |
|---|---:|---:|---:|---|---|
| **Cubic $f(5)$** | $450$ | **$370$** | **$-80$** | Tutte–Coxeter with $20\,H_{15} + 10\,H_7$ | `graph_f5_370_cubic.txt` |
| **General $g(5)$** | $450$ | **$345$** | **$-105$** | Tutte–Coxeter with $15\,H_{15} + 15\,H_8^*$ ($d_4 = 15$) | `graph_g5_345.txt` |
| **General $g(4)$** | $78$ | **$72$** | **$-6$** | Petersen with $6\,H_8^* + 3\,H_7 + 1\,T_3$ ($d_4 = 6$) | `graph_g4_72.txt` |
| **General $g(4)$ (low $d_4$)** | $78$ | **$73$** | **$-5$** | Petersen with $3\,H_8^* + 7\,H_7$ ($d_4 = 3$) | `graph_g4_73.txt` |

All four constructions and proofs are independently verified in ~0.2 seconds by the zero-dependency Python 3 script `verify_erdos64_records.py` included in this repository.

---

## 2. 3-Port Gadget Expansions & Cycle Projection

**Definition (3-Port Gadget).** A *3-port gadget* is a connected simple graph $H$ with three distinguished *port vertices* $\{p_0, p_1, p_2\}$ of degree $2$, such that every internal vertex $v \in V(H) \setminus \{p_0, p_1, p_2\}$ has degree $\ge 3$. For each unordered pair of distinct ports $\{p_i, p_j\}$, define its *port path-length set* $P_{ij}(H)$ to be the set of vertex counts of all simple paths in $H$ from $p_i$ to $p_j$.

Given a connected 3-regular base graph $B$, a *3-port gadget expansion* $G = B(\{(H_u, \pi_u)\}_{u \in V(B)})$ replaces each vertex $u \in V(B)$ by a disjoint copy of a 3-port gadget $H_u$ together with a bijection $\pi_u$ assigning the three ports of $H_u$ to the three edges of $B$ incident to $u$. Each base edge $uv \in E(B)$ then becomes a single bridge edge joining the corresponding ports of $H_u$ and $H_v$. Consequently, every port attains degree $3$ in $G$, so $\delta(G) \ge 3$ (and $G$ is 3-regular whenever every $H_u$ has all internal vertices of degree $3$).

**Lemma 1 (3-Edge-Cut Cycle Projection).** *Let $G$ be a 3-port gadget expansion of a connected 3-regular base graph $B$. Every simple cycle $C$ in $G$ is one of two disjoint types:*

1. ***Internal cycle:*** $V(C) \subseteq V(H_u)$ *for a single vertex $u \in V(B)$.*
2. ***Lifted base cycle:*** $C$ *traverses the bridge edges of a unique simple cycle $C_B = (u_0, u_1, \dots, u_{L-1})$ in $B$, visiting each gadget $H_{u_r}$ exactly once along a simple path between its two ports corresponding to edges $u_{r-1}u_r$ and $u_r u_{r+1}$. Its length is*
   $$\vert{}V(C)\vert{} = \sum_{r=0}^{L-1} \ell_r, \qquad \ell_r \in P_{i_r, j_r}(H_{u_r}).$$

*Proof.* For each $u \in V(B)$, the three bridge edges incident to $H_u$ form a 3-edge cut separating $V(H_u)$ from $V(G) \setminus V(H_u)$. Any simple cycle $C$ crosses any edge cut an even number of times, so $C$ uses either $0$ or $2$ of the three bridge edges leaving $H_u$. If $C$ uses $0$ bridge edges for every $u$, then $C$ lies inside a single gadget $H_u$. Otherwise, contracting each $H_u$ to a single vertex maps $C$ onto a closed trail in $B$ in which every visited vertex has degree $2$—i.e., a simple cycle $C_B$ of $B$—and inside each $H_{u_r}$ the intersection $C \cap H_{u_r}$ is a single simple path joining the two used ports. Since the vertex sets $V(H_{u_r})$ are pairwise disjoint, $\vert{}V(C)\vert{}$ is the sum of the vertex counts of these paths. $\square$

**Corollary 1 (Window Calculus).** *If every $P_{ij}(H_u)$ is a contiguous integer interval $[\mathrm{lo}_{ij}(H_u),\, \mathrm{hi}_{ij}(H_u)]$, then the set of cycle lengths lifting from a base cycle $C_B$ is the exact contiguous integer interval*
$$\left[\,\sum_{r=0}^{L-1} \mathrm{lo}_{i_r, j_r}(H_{u_r}),\;\; \sum_{r=0}^{L-1} \mathrm{hi}_{i_r, j_r}(H_{u_r})\,\right].$$

---

## 3. Gadgets $T_3$, $H_7$, $H_8^*$, and $H_{15}$

In all four gadgets below, the three ports are vertices $\{0, 1, 2\}$.

1. **Triangle $T_3$ ($3$ vertices, cubic):** $E(T_3) = \{(0,1), (1,2), (2,0)\}$.
   * Internal cycles: $C_3$ only ($\{C_4, C_8, C_{16}\}$-free).
   * Path-length sets: $P_{01} = P_{02} = P_{12} = [2..3]$.

2. **Cubic 1-Boost Gadget $H_7$ ($7$ vertices, cubic):**
   $$E(H_7) = \{(0,3),(0,5),(3,4),(4,1),(1,3),(5,6),(6,2),(2,5),(4,6)\}.$$
   * Internal cycles: $\{C_4, C_8, C_{16}\}$-free (verified directly; max cycle length $\le 7$).
   * Path-length sets: $P_{01} = [3..7]$, $P_{02} = [3..7]$, $P_{12} = [4..7]$.
   * *Boost profile:* **1** port pair ($\{1, 2\}$, opposite port $0$) achieves minimum path length $4$.

3. **New 2-Boost Super-Gadget $H_8^*$ ($8$ vertices, one internal degree-4 vertex):**
   $$E(H_8^*) = \{(0,3),(0,4),(1,5),(1,6),(2,5),(2,7),(3,4),(3,6),(3,7),(4,5),(6,7)\}.$$
   Vertex $3$ has degree $4$ (joining two triangles $\{0,3,4\}$ and $\{3,6,7\}$ in a bowtie, bridged to ports $1, 2$ via vertex $5$); all other internal vertices $\{4,5,6,7\}$ have degree $3$.
   * Internal cycles: $\{C_4, C_8, C_{16}\}$-free (verified directly; max cycle length $\le 7$).
   * Path-length sets: $P_{01} = [4..8]$, $P_{02} = [4..8]$, $P_{12} = [3..8]$.
   * *Boost profile:* **2** port pairs ($\{0, 1\}$ and $\{0, 2\}$) achieve minimum path length $4$, at a cost of only $+1$ vertex over $H_7$.

4. **Level-5 Cubic Gadget $H_{15} = K_3(V_1, H_7, H_7)$ ($15$ vertices, cubic):**
   Constructed by taking two disjoint copies of $H_7$ on $\{1,3,4,5,6,7,8\}$ (ports $1,3,4$) and $\{2,9,10,11,12,13,14\}$ (ports $2,9,10$), adding port vertex $0$, and joining edges $(0,3), (0,9), (4,10)$.
   * Internal cycles: $\{C_4, C_8, C_{16}\}$-free (verified directly; max cycle length $\le 15$).
   * Path-length sets: $P_{01} = [4..15]$, $P_{02} = [4..15]$, $P_{12} = [6..15]$.

**Proposition 1 (Computational Optimality of $H_8^*$).** *Exhaustive CaDiCaL SAT verification over all connected $\{C_4, C_8\}$-free 3-port gadgets establishes that:*
* *No $\{C_4, C_8\}$-free 3-port gadget with unrestricted internal degrees ($\ge 3$) exists with: $1$ boosted corner ($\min \ge 4$) on $k \le 6$ vertices; $2$ boosted corners on $k \le 7$ vertices; $2$ boosted corners and no length-8 path on $k = 8$ vertices; $3$ boosted corners on $k \le 10$ vertices; or any corner with $\min \ge 5$ on $k \le 10$ vertices.*
* *No cubic $\{C_4, C_8\}$-free 3-port gadget exists with $\ge 2$ boosted corners or any corner with $\min \ge 5$ on $k \in \{9, 11, 13\}$ vertices.*

*Thus $H_8^*$ is the smallest and sharpest $\{C_4, C_8\}$-free 2-boost 3-port gadget through $k = 10$ vertices.*

---

## 4. Theorem 1: Purely Cubic $f(5) \le 370$ and General $g(5) \le 345$

Let $T_{30}$ denote the **Tutte–Coxeter graph** (Tutte's 8-cage) on vertex set $\{0, 1, \dots, 29\}$, defined in LCF notation by $[-13, -9, 7, -7, 9, 13]^5$: each vertex $i \in \mathbb{Z}_{30}$ is adjacent to $i - 1$, $i + 1$, and $i + s_{i \bmod 6} \pmod{30}$ where $(s_0, \dots, s_5) = (-13, -9, 7, -7, 9, 13)$.

For each $u \in \{0, \dots, 29\}$, list its three neighbors in ascending numerical order as $N(u) = (w_0, w_1, w_2)$. We specify an expansion by two length-30 vectors:
* `GTYPE[u]` $\in \{2, 3, 4\}$ denoting $H_7$ ($2$), $H_8^*$ ($3$), or $H_{15}$ ($4$);
* `GORIENT[u]` $= o_u \in \{0, 1, 2\}$ specifying that port $0$ of gadget $H_u$ attaches to neighbor $w_{o_u}$, port $1$ to $w_{(o_u+1)\bmod 3}$, and port $2$ to $w_{(o_u+2)\bmod 3}$.

Under this convention, when a base cycle passes through $u$ skipping neighbor slot $s \in \{0, 1, 2\}$ (i.e., entering and exiting via the other two slots), its minimum vertex contribution inside $H_u$ is:
$$\mathrm{lo}(u, s) = \begin{cases} 4 & \text{if } H_u = H_7 \text{ and } s = o_u, \\ 3 & \text{if } H_u = H_7 \text{ and } s \ne o_u, \end{cases} \qquad \mathrm{lo}(u, s) = \begin{cases} 3 & \text{if } H_u = H_8^* \text{ and } s = o_u, \\ 4 & \text{if } H_u = H_8^* \text{ and } s \ne o_u, \end{cases} \qquad \mathrm{lo}(u, s) = \begin{cases} 6 & \text{if } H_u = H_{15} \text{ and } s = o_u, \\ 4 & \text{if } H_u = H_{15} \text{ and } s \ne o_u. \end{cases}$$

**Theorem 1.**
1. *There exists a connected 3-regular graph $G_{370}$ on **$370$ vertices** ($555$ edges) avoiding all cycle lengths in $\{4, 8, 16, 17, \dots, 32\}$. Hence $f(5) \le 370$.*
2. *There exists a connected graph $G_{345}$ on **$345$ vertices** ($525$ edges) with $\delta(G_{345}) = 3$ (fifteen degree-4 vertices) avoiding all cycle lengths in $\{4, 8, 16, 17, \dots, 32\}$. Hence $g(5) \le 345$.*

*Proof.* Define $G_{370}$ (`20 H15 + 10 H7`) and $G_{345}$ (`15 H15 + 15 H8*`) as expansions of $T_{30}$ with:

```text
G_370:
  GTYPE   = [2, 2, 2, 2, 4, 4, 2, 2, 4, 4, 2, 4, 4, 4, 2, 4, 4, 4, 4, 2, 4, 2, 4, 4, 4, 4, 4, 4, 4, 4]
  GORIENT = [2, 2, 2, 1, 2, 0, 0, 2, 2, 1, 0, 2, 0, 1, 0, 2, 1, 2, 0, 2, 2, 1, 2, 2, 2, 0, 1, 1, 1, 2]

G_345:
  GTYPE   = [4, 3, 3, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3, 4, 4, 4, 4, 3, 4, 4, 3, 4, 3, 3, 4, 3, 3, 3, 3, 3]
  GORIENT = [1, 2, 0, 0, 1, 2, 1, 2, 2, 1, 0, 0, 2, 0, 0, 1, 0, 0, 2, 0, 2, 0, 2, 0, 0, 2, 0, 1, 1, 2]
```

By construction, $\vert{}V(G_{370})\vert{} = 20(15) + 10(7) = 370$ (all degrees $3$) and $\vert{}V(G_{345})\vert{} = 15(15) + 15(8) = 345$ ($330$ vertices of degree $3$, $15$ vertices of degree $4$). Both graphs are simple and connected. By Lemma 1, every simple cycle $C$ is either internal or lifted from a simple cycle $C_B$ of $T_{30}$:

1. **Internal cycles:** Every gadget in $\{H_7, H_8^*, H_{15}\}$ has at most $15$ vertices and is verified $\{C_4, C_8, C_{16}\}$-free. Hence no internal cycle has length in $\{4, 8, 16, 17, \dots, 32\}$.
2. **Lifted cycles of base length $L \ge 12$:** $T_{30}$ is bipartite of girth $8$, so every simple cycle of $T_{30}$ has even length $L \in \{8, 10, 12, \dots, 30\}$. Because $\mathrm{lo}(u, s) \ge 3$ for every vertex $u$ and every slot $s$ across $\{H_7, H_8^*, H_{15}\}$, every lifted cycle from a base cycle of length $L \ge 12$ has length at least $3L \ge 36 > 32$.
3. **Lifted cycles of base length $L \in \{8, 10\}$:** $T_{30}$ contains exactly $90$ cycles of length $8$ and $72$ cycles of length $10$. Exhaustive evaluation of $\sum_{r=0}^{L-1} \mathrm{lo}(u_r, s_r)$ over all $90$ eight-cycles and all $72$ ten-cycles (checked by `verify_erdos64_records.py`) gives:
   * In $G_{370}$: $\min_{C_8} \mathrm{lo}(C_8) = 33$ and $\min_{C_{10}} \mathrm{lo}(C_{10}) = 40$.
   * In $G_{345}$: $\min_{C_8} \mathrm{lo}(C_8) = 33$ and $\min_{C_{10}} \mathrm{lo}(C_{10}) = 40$.

Thus every lifted base cycle in both $G_{370}$ and $G_{345}$ has length $\ge 33$, so neither graph contains any cycle of length in $\{4, 8, 16, 17, \dots, 32\}$. $\square$

*Remark (Proximity to the Tutte–Coxeter Pigeonhole Floor).* Each vertex of $T_{30}$ lies in $24$ eight-cycles ($8$ per port pair). Writing $n_{15}, n_8, n_7$ for the counts of $H_{15}, H_8^*, H_7$ ($n_{15} + n_8 + n_7 = 30$) and summing $\mathrm{lo}(C_8) \ge 33$ over all $90$ eight-cycles yields
$$90 \cdot 33 \le 90 \cdot 24 + 40\,n_{15} + 16\,n_8 + 8\,n_7 \iff 4\,n_{15} + n_8 \ge 72.$$
Hence any $\{H_{15}, H_7\}$ expansion of $T_{30}$ requires $n_{15} \ge 18$ ($n \ge 354$), and any $\{H_{15}, H_8^*, H_7\}$ expansion requires $n \ge 338$ ($14\,H_{15} + 16\,H_8^*$). Our verified records $n = 370$ and $n = 345$ lie within $16$ and $7$ vertices of these respective pigeonhole lower bounds.

---

## 5. Theorem 2: General $\delta \ge 3$ Bounds $g(4) \le 72$ and $g(4) \le 73$

On the 10-vertex **Petersen graph** $P_{10}$ (girth $5$, twelve $5$-cycles), every vertex lies in six $5$-cycles ($2$ per port pair), and every $5$-cycle needs at least $2$ boosted corners ($\min = 4$) to push its lifted lower bound from $15$ to $17 > 16$—a total requirement of $24$ corner-boost incidences. Ten copies of cubic $H_7$ supply only $10 \times 2 = 20 < 24$ incidences, explaining why $P_{10}$ cannot be expanded using $H_7$ alone.

Because $H_8^*$ boosts **two** port pairs ($4$ incidences per copy), replacing even three copies of $H_7$ with $H_8^*$ supplies $7(2) + 3(4) = 26 \ge 24$ incidences, immediately unlocking $P_{10}$ below $78$ vertices.

**Theorem 2.**
1. *There exists a connected simple graph $G_{72}$ on **$72$ vertices** ($111$ edges, six degree-4 vertices, $66$ degree-3 vertices) obtained by expanding $P_{10}$ with $6\,H_8^* + 3\,H_7 + 1\,T_3$ that avoids all cycle lengths in $\{4, 8, 9, 10, 11, 12, 13, 14, 15, 16\}$. Hence $g(4) \le 72$.*
2. *There exists a connected simple graph $G_{73}$ on **$73$ vertices** ($111$ edges, three degree-4 vertices, $70$ degree-3 vertices) obtained by expanding $P_{10}$ with $3\,H_8^* + 7\,H_7$ that avoids all cycle lengths in $\{4, 8, 9, 10, 11, 12, 13, 14, 15, 16\}$. Hence $g(4) \le 73$ with only three non-cubic vertices.*

*Proof.* The explicit edge lists of $G_{72}$ and $G_{73}$ are stored in `graph_g4_72.txt` and `graph_g4_73.txt`. Direct exhaustive DFS cycle counting on the raw edge lists (`verify_erdos64_records.py`) certifies that both graphs are simple, connected, satisfy $\delta(G) = 3$, and have exact counts $(C_4, C_8, C_{16}) = (0, 0, 0)$. Moreover, in both expansions every internal cycle has length $\le 7$, while every base cycle $C_B$ of $P_{10}$ ($L \ge 5$) uses at most one $T_3$ and at least four gadgets in $\{H_7, H_8^*\}$, so $\mathrm{hi}(C_B) \ge 3 + 4(7) = 31 > 16$. Since $16 \notin [\mathrm{lo}(C_B), \mathrm{hi}(C_B)]$, Corollary 1 forces $\mathrm{lo}(C_B) \ge 17$ for every base cycle of $P_{10}$; hence every cycle length in $\{8, 9, \dots, 16\}$ is absent. Exact short-cycle counts are:
* $G_{72}$: $C_3 = 19,\; C_4 = 0,\; C_5 = 21,\; C_6 = 36,\; C_7 = 15,\; C_8 = \dots = C_{16} = 0$ ($C_{32} > 0$).
* $G_{73}$: $C_3 = 20,\; C_4 = 0,\; C_5 = 16,\; C_6 = 29,\; C_7 = 13,\; C_8 = \dots = C_{16} = 0$ ($C_{32} > 0$). $\square$

---

## 6. Independent Verification, Artifact Manifest & Disclosure

Every claim in Theorems 1 and 2 can be checked from scratch with standard Python 3 (zero external libraries) in under $0.3$ seconds:

```bash
python3 verify_erdos64_records.py
sha256sum -c SHA256SUMS.txt
```

| Artifact | Description | SHA-256 Prefix (full hashes in `SHA256SUMS.txt`) |
|---|---|---|
| `graph_f5_370_cubic.txt` | $n = 370,\; m = 555$, 3-regular, $\{C_4, C_8, C_{16}, \dots, C_{32}\}$-free | `e9760e8682039065...` |
| `graph_g5_345.txt` | $n = 345,\; m = 525$, $\delta = 3$ ($d_4 = 15$), $\{C_4, C_8, C_{16}, \dots, C_{32}\}$-free | `ef776a98f0a01487...` |
| `graph_g4_72.txt` | $n = 72,\; m = 111$, $\delta = 3$ ($d_4 = 6$), $\{C_4, C_8, \dots, C_{16}\}$-free | `f7ed15c2c0c6876b...` |
| `graph_g4_73.txt` | $n = 73,\; m = 111$, $\delta = 3$ ($d_4 = 3$), $\{C_4, C_8, \dots, C_{16}\}$-free | `6a14d5fd77acbfad...` |
| `verify_erdos64_records.py` | Standalone zero-dependency verifier | *(see `SHA256SUMS.txt`)* |

**Attribution & Methodology Disclosure.** The 3-port gadget census, base-expansion search, CaDiCaL (PySAT) SAT encodings, and mathematical write-up were produced using **Gemini (Google)** in a research session directed by the author. All final graph constructions, edge lists, and proofs are completely self-contained and independently verified without external solvers by `verify_erdos64_records.py`.


---

## References

1. P. Erdős, *Some of my favorite problems in various branches of combinatorics*, Matematiche (Catania) **47** (1992), 231–240.
2. G. Exoo, *Graphs without cycles of length $2^k$* (unpublished constructions: $n = 78$ for $k=4$, $n = 450$ for $k=5$; cited in Markström 2004 and Garcia 2026).
3. K. Markström, *Extremal graphs for some problems on cycles in graphs*, Congr. Numer. **171** (2004), 179–192.
4. D. Garcia, *On the Erdős–Gyárfás Conjecture: Exact Minimum Orders, Repaired Constructions, and Structural Bounds*, arXiv:2609.04686 (2026).
5. G. Ducoffe and B. Dumitru, *Computational lower bounds for the Erdős–Gyárfás conjecture*, arXiv:2609.28594 (2026).
