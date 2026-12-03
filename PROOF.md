# Improved Upper Bounds for Power-of-Two-Cycle-Free Graphs (Erdős Problem #64)

## 1. Introduction & Summary of Results

The Erdős–Gyárfás conjecture (Erdős Problem #64) asks whether every finite simple graph with minimum degree $\delta(G) \ge 3$ contains a cycle of length $2^m$ for some integer $m \ge 2$. Following the notation of Exoo and Garcia (2026), let:

* $f(k)$ denote the minimum number of vertices in a connected **3-regular (cubic)** graph containing no cycle of length $2^m$ for $2 \le m \le k$, and
* $g(k)$ denote the corresponding minimum number of vertices over all connected simple graphs with **minimum degree $\delta(G) \ge 3$**.

Previously, the smallest published upper-bound constructions gave $f(4) \le 78$ and $f(5) \le 450$ (Exoo [2]; with the orientation of the $n=450$ construction repaired and $g(3) = f(3) = 24$ proved exact by Garcia [4], arXiv:2609.04686, Sep 2026), with no smaller constructions known for general $\delta(G) \ge 3$ graphs. In addition, Maria Olsen's repository (`mcolsen/erdos-gyarfas`, October 2026) [6] independently documents a $370$-vertex cubic construction achieving the $370$ bound under the same Tutte–Coxeter gadget framework and cycle gap; our $370$-vertex witness $G_{370}$ is a distinct, non-isomorphic construction (confirmed by differing vertex shortest-path distance profiles) rather than a new record for $f(5)$.

We establish four explicit witnesses improving on the standing published bounds of $78$ and $450$ (alongside an independent, non-isomorphic $370$-vertex witness matching the $370$ bound), summarized below. *(Scope note: these are finite upper-bound witnesses only and do not resolve Erdős Problem #64; our $k=4$ graphs contain $C_{32}$ and our $k=5$ graphs contain $C_{64}$.)*

| Target | Standing Published Bound | Witness Order | Shift vs. Published | Construction | File |
|---|---:|---:|---:|---|---|
| **Cubic $f(5)$ (independent witness)** | $450$ | **$370$** *(matches Olsen 2026 [6])* | $-80$ | Tutte–Coxeter with $20\,H_{15} + 10\,H_7$ | `graph_f5_370_cubic.txt` |
| **General $g(5)$** | $450$ | **$345$** | **$-105$** | Tutte–Coxeter with $15\,H_{15} + 15\,H_8^*$ ($d_4 = 15$) | `graph_g5_345.txt` |
| **General $g(4)$** | $78$ | **$72$** | **$-6$** | Petersen with $6\,H_8^* + 3\,H_7 + 1\,T_3$ ($d_4 = 6$) | `graph_g4_72.txt` |
| **General $g(4)$ (low $d_4$)** | $78$ | **$73$** | **$-5$** | Petersen with $3\,H_8^* + 7\,H_7$ ($d_4 = 3$) | `graph_g4_73.txt` |

All four constructions and proofs are independently verified in under $0.5$ seconds by the zero-dependency Python 3 script `verify_erdos64_records.py` included in this repository[span_1](start_span)[span_1](end_span).

---

## 2. 3-Port Gadget Expansions & Cycle Projection

**Definition (3-Port Gadget).** A *3-port gadget* is a connected simple graph $H$ with three distinguished *port vertices* $\{p_0, p_1, p_2\}$ of degree $2$, such that every internal vertex $v \in V(H) \setminus \{p_0, p_1, p_2\}$ has degree $\ge 3$. For each unordered pair of distinct ports $\{p_i, p_j\}$, define its *port path-length set* $P_{ij}(H)$ to be the set of vertex counts of all simple paths in $H$ from $p_i$ to $p_j$.

Given a connected **simple cubic base graph** $B$, a *3-port gadget expansion* $G = B(\{(H_u, \pi_u)\}_{u \in V(B)})$ replaces each vertex $u \in V(B)$ by a disjoint copy of a 3-port gadget $H_u$ together with a bijection $\pi_u$ assigning the three ports of $H_u$ to the three edges of $B$ incident to $u$. Each base edge $uv \in E(B)$ then becomes a single **inter-gadget edge** joining the corresponding ports of $H_u$ and $H_v$. Consequently, every port attains degree $3$ after attachment, so $\delta(G) \ge 3$ (and $G$ is 3-regular whenever every $H_u$ has all internal vertices of degree $3$).

**Lemma 1 (3-Edge-Cut Cycle Projection).** *Let $G$ be a 3-port gadget expansion of a connected simple cubic base graph $B$. Every simple cycle $C$ in $G$ is one of two disjoint types:*

1. ***Internal cycle:*** $V(C) \subseteq V(H_u)$ *for a single vertex $u \in V(B)$.*
2. ***Lifted base cycle:*** $C$ *traverses the inter-gadget edges of a unique simple cycle $C_B = (u_0, u_1, \dots, u_{L-1})$ in $B$, visiting each gadget $H_{u_r}$ once along a simple path between its two ports corresponding to edges $u_{r-1}u_r$ and $u_r u_{r+1}$. Its length is*
   $$\vert{}V(C)\vert{} = \sum_{r=0}^{L-1} \ell_r, \qquad \ell_r \in P_{i_r, j_r}(H_{u_r}).$$

*Proof.* For each $u \in V(B)$, the three inter-gadget edges incident to $H_u$ form a 3-edge cut separating $V(H_u)$ from $V(G) \setminus V(H_u)$. Any simple cycle $C$ crosses any edge cut an even number of times, so $C$ uses either $0$ or $2$ of the three inter-gadget edges leaving $H_u$. If $C$ uses $0$ inter-gadget edges for every $u$, then $C$ lies inside a single gadget $H_u$. Otherwise, contracting each $H_u$ to a single vertex maps $C$ onto a closed trail in the simple base graph $B$ in which every visited vertex has degree $2$—i.e., a simple cycle $C_B$ of $B$—and inside each $H_{u_r}$ the intersection $C \cap H_{u_r}$ is a single simple path joining the two used ports (possibly traversing the third port without taking its external inter-gadget edge). Since the vertex sets $V(H_{u_r})$ are pairwise disjoint, $\vert{}V(C)\vert{}$ is the sum of the vertex counts of these paths. $\square$

**Corollary 1 (Window Calculus).** *If every $P_{ij}(H_u)$ is a contiguous integer interval $[\mathrm{lo}_{ij}(H_u),\, \mathrm{hi}_{ij}(H_u)]$, then the set of cycle lengths lifting from a simple base cycle $C_B$ is the exact contiguous integer interval*
$$\left[\,\sum_{r=0}^{L-1} \mathrm{lo}_{i_r, j_r}(H_{u_r}),\;\; \sum_{r=0}^{L-1} \mathrm{hi}_{i_r, j_r}(H_{u_r})\,\right],$$
*and every integer in this interval is realized by a simple cycle in $G$.*

---

## 3. Gadgets $T_3$, $H_7$, $H_8^*$, and $H_{15}$

In all four gadgets below, the three ports are vertices $\{0, 1, 2\}$ (cubic after attachment).

1. **Triangle $T_3$ ($3$ vertices, cubic after attachment):** $E(T_3) = \{(0,1), (1,2), (2,0)\}$.
   * Internal cycles: $C_3$ only ($\{C_4, C_8, C_{16}\}$-free).
   * Path-length sets (measured in vertices along simple paths): $P_{01} = P_{02} = P_{12} = [2..3]$.

2. **Cubic 1-Boost Gadget $H_7$ ($7$ vertices, cubic after attachment):**
   $$E(H_7) = \{(0,3),(0,5),(3,4),(4,1),(1,3),(5,6),(6,2),(2,5),(4,6)\}.$$
   * Internal cycles: $\{C_4, C_8, C_{16}\}$-free (verified directly; max cycle length $\le 7$).
   * Path-length sets: $P_{01} = [3..7]$, $P_{02} = [3..7]$, $P_{12} = [4..7]$.
   * *Boost profile:* **1** port pair ($\{1, 2\}$, opposite port $0$) achieves minimum path length $4$.

3. **2-Boost Super-Gadget $H_8^*$ ($8$ vertices, one internal degree-4 vertex):**
   $$E(H_8^*) = \{(0,3),(0,4),(1,5),(1,6),(2,5),(2,7),(3,4),(3,6),(3,7),(4,5),(6,7)\}.$$
   Vertex $3$ has degree $4$ (joining two triangles $\{0,3,4\}$ and $\{3,6,7\}$ in a bowtie, bridged to ports $1, 2$ via vertex $5$); all other internal vertices $\{4,5,6,7\}$ have degree $3$.
   * Internal cycles: $\{C_4, C_8, C_{16}\}$-free (verified directly; max cycle length $\le 7$).
   * Path-length sets: $P_{01} = [4..8]$, $P_{02} = [4..8]$, $P_{12} = [3..8]$.
   * *Boost profile:* **2** port pairs ($\{0, 1\}$ and $\{0, 2\}$) achieve minimum path length $4$, at a cost of only $+1$ vertex over $H_7$.

4. **Level-5 Cubic Gadget $H_{15}$ ($15$ vertices, cubic after attachment):**
   Constructed by taking two disjoint copies of $H_7$ under the **explicit ordered vertex maps** $m_1 = (1, 3, 4, 5, 6, 7, 8)$ (ports $1, 3, 4$) and $m_2 = (2, 9, 10, 11, 12, 13, 14)$ (ports $2, 9, 10$), with port vertex $0$ and joining edges $(0,3), (0,9), (4,10)$. *(Using these exact ordered maps is essential; non-equivalent relabelings of the two halves can introduce an internal $C_8$.)*
   * Internal cycles: $\{C_4, C_8, C_{16}\}$-free (verified directly; max cycle length $\le 15$).
   * Path-length sets: $P_{01} = [4..15]$, $P_{02} = [4..15]$, $P_{12} = [6..15]$.

**Proposition 1 (Verified Properties of $H_8^*$ and Scope of Gadget Searches).** *Direct verification confirms that $H_8^*$ is $\{C_4, C_8\}$-free on $8$ vertices with port path-length sets $P_{01} = P_{02} = [4..8]$ and $P_{12} = [3..8]$ (two port pairs with minimum path length $4$, measured in vertices). Broader exhaustiveness and non-existence claims over larger gadget orders and degree classes depend on external SAT/search runs not reproduced inside `verify_erdos64_records.py` alone, and are left as separate claims requiring full search evidence.*

---

## 4. Theorem 1: Purely Cubic $f(5) \le 370$ Witness and General $g(5) \le 345$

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
