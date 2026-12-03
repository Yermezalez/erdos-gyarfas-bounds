#!/usr/bin/env python3
"""
Independent, zero-dependency pure-Python verifier for Erdős–Gyárfás (Erdős #64)
upper-bound graph witnesses:
  - g(4) <= 72  (min deg >= 3, 6 deg-4 vertices, {C4, C8, C16}-free)
  - g(4) <= 73  (min deg >= 3, 3 deg-4 vertices, {C4, C8, C16}-free)
  - f(5) <= 370 (3-regular / cubic, {C4, C8, C16, C32}-free)
  - g(5) <= 345 (min deg >= 3, 15 deg-4 vertices, {C4, C8, C16, C32}-free)
"""
import hashlib
import os
import sys
import time

if not __debug__:
    raise RuntimeError("Refusing to run with assertions disabled (e.g., python -O).")

# --- 3-Port Gadgets (ports are vertices 0, 1, 2) ---
H7_EDGES = [(0, 3), (0, 5), (3, 4), (4, 1), (1, 3), (5, 6), (6, 2), (2, 5), (4, 6)]
H8STAR_EDGES = [(0, 3), (0, 4), (1, 5), (1, 6), (2, 5), (2, 7), (3, 4), (3, 6), (3, 7), (4, 5), (6, 7)]


def build_h15_edges():
    # Ordered local vertex maps for the two H7 halves:
    # m1 = [1, 3, 4, 5, 6, 7, 8] (ports 1, 3, 4), m2 = [2, 9, 10, 11, 12, 13, 14] (ports 2, 9, 10)
    m1 = [1, 3, 4, 5, 6, 7, 8]
    m2 = [2, 9, 10, 11, 12, 13, 14]
    es = [(m1[a], m1[b]) for a, b in H7_EDGES] + [(m2[a], m2[b]) for a, b in H7_EDGES]
    es.extend([(0, 3), (0, 9), (4, 10)])
    return sorted((min(u, v), max(u, v)) for u, v in es)


H15_EDGES = build_h15_edges()

# --- Exact Verified Edge Lists for g(4) <= 72 and g(4) <= 73 ---
REC_72_EDGES = [
    (0,1),(0,2),(0,3),(1,2),(1,26),(2,36),(3,6),(3,7),(4,8),(4,9),(4,11),(5,8),(5,10),(5,45),
    (6,7),(6,9),(6,10),(7,8),(9,10),(11,14),(11,15),(12,16),(12,17),(12,19),(13,16),(13,18),(13,55),
    (14,15),(14,17),(14,18),(15,16),(17,18),(19,20),(19,23),(20,21),(20,22),(21,22),(21,24),(22,27),
    (23,24),(23,25),(24,25),(25,58),(26,29),(26,30),(27,31),(27,32),(28,31),(28,33),(28,64),(29,30),
    (29,32),(29,33),(30,31),(32,33),(34,37),(34,38),(34,49),(35,39),(35,40),(35,56),(36,39),(36,41),
    (37,38),(37,40),(37,41),(38,39),(40,41),(42,43),(42,46),(42,65),(43,44),(43,45),(44,45),(44,47),
    (46,47),(46,48),(47,48),(48,57),(49,50),(49,53),(50,51),(50,52),(51,52),(51,54),(52,66),(53,54),
    (53,55),(54,55),(56,59),(56,60),(57,61),(57,62),(58,61),(58,63),(59,60),(59,62),(59,63),(60,61),
    (62,63),(64,67),(64,68),(65,69),(65,70),(66,69),(66,71),(67,68),(67,70),(67,71),(68,69),(70,71)
]

REC_73_EDGES = [
    (0,3),(0,4),(0,30),(1,5),(1,6),(1,43),(2,5),(2,7),(2,8),(3,4),(3,6),(3,7),(4,5),(6,7),(8,9),(8,12),
    (9,10),(9,11),(10,11),(10,13),(11,16),(12,13),(12,14),(13,14),(14,47),(15,18),(15,19),(15,53),(16,20),
    (16,21),(17,20),(17,22),(17,26),(18,19),(18,21),(18,22),(19,20),(21,22),(23,24),(23,27),(23,59),(24,25),
    (24,26),(25,26),(25,28),(27,28),(27,29),(28,29),(29,33),(30,31),(30,34),(31,32),(31,33),(32,33),(32,35),
    (34,35),(34,36),(35,36),(36,69),(37,38),(37,41),(37,51),(38,39),(38,40),(39,40),(39,42),(40,62),(41,42),
    (41,43),(42,43),(44,45),(44,48),(44,72),(45,46),(45,47),(46,47),(46,49),(48,49),(48,50),(49,50),(50,65),
    (51,54),(51,55),(52,56),(52,57),(52,66),(53,56),(53,58),(54,55),(54,57),(54,58),(55,56),(57,58),(59,60),
    (59,63),(60,61),(60,62),(61,62),(61,64),(63,64),(63,65),(64,65),(66,67),(66,70),(67,68),(67,69),(68,69),
    (68,71),(70,71),(70,72),(71,72)
]

# --- Tutte-Coxeter Expansions for f(5) <= 370 (cubic) & g(5) <= 345 ---
GTYPE_370   = [2, 2, 2, 2, 4, 4, 2, 2, 4, 4, 2, 4, 4, 4, 2, 4, 4, 4, 4, 2, 4, 2, 4, 4, 4, 4, 4, 4, 4, 4]
GORIENT_370 = [2, 2, 2, 1, 2, 0, 0, 2, 2, 1, 0, 2, 0, 1, 0, 2, 1, 2, 0, 2, 2, 1, 2, 2, 2, 0, 1, 1, 1, 2]

GTYPE_345   = [4, 3, 3, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3, 4, 4, 4, 4, 3, 4, 4, 3, 4, 3, 3, 4, 3, 3, 3, 3, 3]
GORIENT_345 = [1, 2, 0, 0, 1, 2, 1, 2, 2, 1, 0, 0, 2, 0, 0, 1, 0, 0, 2, 0, 2, 0, 2, 0, 0, 2, 0, 1, 1, 2]

EXPECTED_SHA256_PREFIX = {
    "graph_g4_72.txt":        "f7ed15c2c0c6876b",
    "graph_g4_73.txt":        "6a14d5fd77acbfad",
    "graph_f5_370_cubic.txt": "e9760e8682039065",
    "graph_g5_345.txt":       "ef776a98f0a01487",
}


def build_adj(n, edges):
    adj = [set() for _ in range(n)]
    seen = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, f"Invalid edge {(u, v)}"
        e = (u, v) if u < v else (v, u)
        assert e not in seen, f"Duplicate edge {e}"
        seen.add(e)
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_connected(adj):
    vis = {0}
    q = [0]
    for u in q:
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                q.append(w)
    return len(vis) == len(adj)


def exact_cycle_count(adj, L):
    n = len(adj)
    adj_list = [sorted(a) for a in adj]
    cnt = 0
    for s in range(n):
        stack = [(s, 0, 1 << s)]
        while stack:
            curr, d, vis = stack.pop()
            if d == L - 1:
                if s in adj[curr]:
                    cnt += 1
            else:
                for nxt in adj_list[curr]:
                    if nxt > s and not (vis & (1 << nxt)):
                        stack.append((nxt, d + 1, vis | (1 << nxt)))
    return cnt // 2


def all_simple_step_lengths(adj, src, dst):
    """Returns sorted vertex counts (= edge_path_length + 1 = step lengths) of simple src-dst paths."""
    lengths = set()
    stack = [(src, 1, 1 << src)]
    while stack:
        curr, used, vis = stack.pop()
        if curr == dst:
            lengths.add(used)
            continue
        for nxt in adj[curr]:
            if not (vis & (1 << nxt)):
                stack.append((nxt, used + 1, vis | (1 << nxt)))
    return sorted(lengths)


def verify_gadget(name, k, edges, exp_masks):
    adj = build_adj(k, edges)
    assert is_connected(adj)
    degs = [len(a) for a in adj]
    assert degs[:3] == [2, 2, 2] and min(degs[3:]) >= 3
    for L in (4, 8, 16):
        if L <= k:
            assert exact_cycle_count(adj, L) == 0, f"{name} contains C{L}!"
    m01 = all_simple_step_lengths(adj, 0, 1)
    m02 = all_simple_step_lengths(adj, 0, 2)
    m12 = all_simple_step_lengths(adj, 1, 2)
    assert (m01, m02, m12) == exp_masks, f"{name} masks mismatch: {(m01, m02, m12)}"
    print(
        f"  [PASS] Gadget {name:4s} (k={k:2d}, degs={sorted(degs)}): C4=C8=C16=0 | "
        f"P01={m01[0]}..{m01[-1]}, P02={m02[0]}..{m02[-1]}, P12={m12[0]}..{m12[-1]}"
    )


def make_tutte_coxeter():
    n = 30
    shifts = [-13, -9, 7, -7, 9, 13]
    es = set()
    for i in range(n):
        es.add((min(i, (i + 1) % n), max(i, (i + 1) % n)))
        j = (i + shifts[i % len(shifts)]) % n
        es.add((min(i, j), max(i, j)))
    es = sorted(es)
    adj = [sorted(a) for a in build_adj(n, es)]
    return n, es, adj


def expand_tutte(tc_adj, gt, go):
    sizes = {2: 7, 3: 8, 4: 15}
    raw_g = {2: H7_EDGES, 3: H8STAR_EDGES, 4: H15_EDGES}
    m = len(tc_adj)
    N = sum(sizes[t] for t in gt)
    edges = []
    pv_map = {}
    blocks = []
    cur = 0
    for u in range(m):
        t = gt[u]
        base = cur
        cur += sizes[t]
        blocks.append(set(range(base, cur)))
        for x, y in raw_g[t]:
            edges.append((base + x, base + y))
        o = go[u] % 3
        pv = [0, 0, 0]
        pv[o] = base
        pv[(o + 1) % 3] = base + 1
        pv[(o + 2) % 3] = base + 2
        pv_map[u] = pv
    for u in range(m):
        for iu, v in enumerate(tc_adj[u]):
            if u < v:
                edges.append((pv_map[u][iu], pv_map[v][tc_adj[v].index(u)]))
    return N, sorted((min(u, v), max(u, v)) for u, v in edges), blocks


def realized_step_minima_from_graph(N, edges, blocks):
    """Compute port-pair step minima directly from the realized graph edges and blocks."""
    adj = build_adj(N, edges)
    blk_of = {}
    for idx, blk in enumerate(blocks):
        for v in blk:
            blk_of[v] = idx

    port_sets = [set() for _ in range(len(blocks))]
    for u, v in edges:
        bu, bv = blk_of[u], blk_of[v]
        if bu != bv:
            port_sets[bu].add(u)
            port_sets[bv].add(v)

    step_min = {}
    for b_idx, blk in enumerate(blocks):
        ports = sorted(port_sets[b_idx])
        assert len(ports) == 3, f"Block {b_idx} has {len(ports)} ports, expected 3"
        sub_adj = {v: [w for w in adj[v] if w in blk] for v in blk}
        for i in range(3):
            for j in range(i + 1, 3):
                s_lens = all_simple_step_lengths(sub_adj, ports[i], ports[j])
                assert s_lens, f"No path between ports {ports[i]} and {ports[j]} in block {b_idx}"
                step_min[(b_idx, frozenset((ports[i], ports[j])))] = s_lens[0]
    return blk_of, step_min


def render_graph_payload(n, edges):
    lines = [f"{n} {len(edges)}"] + [f"{u} {v}" for u, v in sorted((min(a, b), max(a, b)) for a, b in edges)]
    return ("\n".join(lines) + "\n").encode("utf-8")


def write_or_check_file(filename, payload, expected_prefix=None, overwrite=False):
    actual_sha = hashlib.sha256(payload).hexdigest()
    if expected_prefix is not None:
        assert actual_sha.startswith(expected_prefix), (
            f"SHA-256 mismatch for {filename}: {actual_sha} does not start with {expected_prefix}"
        )
    if os.path.exists(filename) and not overwrite:
        existing_sha = hashlib.sha256(open(filename, "rb").read()).hexdigest()
        if existing_sha != actual_sha:
            raise RuntimeError(
                f"{filename} already exists with different content (existing={existing_sha[:12]}..., "
                f"expected={actual_sha[:12]}...). Pass --overwrite to replace it."
            )
        return actual_sha
    with open(filename, "wb") as f:
        f.write(payload)
    return actual_sha


def main():
    overwrite = "--overwrite" in sys.argv[1:]
    t0 = time.time()
    print("=== 1. VERIFYING 3-PORT GADGETS (H7, H8*, H15) ===")
    verify_gadget("H7", 7, H7_EDGES, ([3, 4, 5, 6, 7], [3, 4, 5, 6, 7], [4, 5, 6, 7]))
    verify_gadget("H8*", 8, H8STAR_EDGES, ([4, 5, 6, 7, 8], [4, 5, 6, 7, 8], [3, 4, 5, 6, 7, 8]))
    verify_gadget("H15", 15, H15_EDGES, (list(range(4, 16)), list(range(4, 16)), list(range(6, 16))))

    print("\n=== 2. DIRECT BRUTE-FORCE VERIFICATION OF g(4) <= 72 & g(4) <= 73 ===")
    for fname, n, edges, exp_d4 in [
        ("graph_g4_72.txt", 72, REC_72_EDGES, 6),
        ("graph_g4_73.txt", 73, REC_73_EDGES, 3),
    ]:
        adj = build_adj(n, edges)
        assert is_connected(adj)
        degs = [len(a) for a in adj]
        d4 = sum(1 for d in degs if d >= 4)
        assert min(degs) == 3 and max(degs) == 4 and d4 == exp_d4
        c4 = exact_cycle_count(adj, 4)
        c8 = exact_cycle_count(adj, 8)
        c16 = exact_cycle_count(adj, 16)
        assert (c4, c8, c16) == (0, 0, 0)
        sha = write_or_check_file(fname, render_graph_payload(n, edges), EXPECTED_SHA256_PREFIX[fname], overwrite)
        print(
            f"  [PASS] {fname:<22} | n={n}, m={len(edges)}, deg=[3..4] (d4={d4}) | "
            f"EXACT (C4,C8,C16)=(0,0,0) | sha256={sha[:16]}..."
        )

    print("\n=== 3. VERIFYING TUTTE-COXETER BASE & f(5) <= 370 (CUBIC), g(5) <= 345 ===")
    tc_n, tc_es, tc_adj = make_tutte_coxeter()
    tc_sets = [set(a) for a in tc_adj]
    assert tc_n == 30 and len(tc_es) == 45 and all(len(a) == 3 for a in tc_adj)
    color = {0: 0}
    q = [0]
    for u in q:
        for w in tc_adj[u]:
            if w not in color:
                color[w] = 1 - color[u]
                q.append(w)
            else:
                assert color[w] != color[u]
    assert len(color) == 30

    by_len = {L: [] for L in range(3, 11)}

    def dfs_tc(s, curr, path, vis):
        d = len(path)
        if d >= 3 and s in tc_sets[curr] and path[1] < curr:
            by_len[d].append(tuple(path))
        if d >= 10:
            return
        for nx in tc_adj[curr]:
            if nx > s and not (vis & (1 << nx)):
                path.append(nx)
                dfs_tc(s, nx, path, vis | (1 << nx))
                path.pop()

    for s in range(30):
        dfs_tc(s, s, [s], 1 << s)
    assert all(len(by_len[L]) == 0 for L in [3, 4, 5, 6, 7, 9])
    assert len(by_len[8]) == 90 and len(by_len[10]) == 72
    print("  [PASS] Tutte-Coxeter(30v, 45e): 3-regular, connected, bipartite, girth=8, C8=90, C10=72")

    for fname, gt, go, exp_n, exp_d4 in [
        ("graph_f5_370_cubic.txt", GTYPE_370, GORIENT_370, 370, 0),
        ("graph_g5_345.txt", GTYPE_345, GORIENT_345, 345, 15),
    ]:
        N, edges, blocks = expand_tutte(tc_adj, gt, go)
        assert N == exp_n
        adj = build_adj(N, edges)
        assert is_connected(adj)
        degs = [len(a) for a in adj]
        d4 = sum(1 for d in degs if d >= 4)
        assert min(degs) == 3 and max(degs) == (3 if exp_d4 == 0 else 4) and d4 == exp_d4

        inter_edge_map = {}
        for blk in blocks:
            cut_edges = [(u, v) for u in blk for v in adj[u] if v not in blk]
            assert len(cut_edges) == 3 and len({u for u, _ in cut_edges}) == 3
        for u in range(tc_n):
            for v in tc_adj[u]:
                if u < v:
                    cross = [(a, b) for a in blocks[u] for b in blocks[v] if b in adj[a]]
                    assert len(cross) == 1, f"Expected 1 inter-gadget edge for TC edge {(u, v)}, got {cross}"
                    inter_edge_map[(u, v)] = cross[0]

        assert exact_cycle_count(adj, 4) == 0 and exact_cycle_count(adj, 8) == 0

        blk_of, step_min = realized_step_minima_from_graph(N, edges, blocks)

        def realized_cycle_step_min(cycle_nodes):
            L = len(cycle_nodes)
            total = 0
            for i in range(L):
                u = cycle_nodes[i]
                prev_u = cycle_nodes[(i - 1) % L]
                next_u = cycle_nodes[(i + 1) % L]
                e_prev = inter_edge_map[(min(prev_u, u), max(prev_u, u))]
                e_next = inter_edge_map[(min(u, next_u), max(u, next_u))]
                p_prev = e_prev[0] if blk_of[e_prev[0]] == u else e_prev[1]
                p_next = e_next[0] if blk_of[e_next[0]] == u else e_next[1]
                assert p_prev != p_next
                total += step_min[(u, frozenset((p_prev, p_next)))]
            return total

        min8 = min(realized_cycle_step_min(c) for c in by_len[8])
        min10 = min(realized_cycle_step_min(c) for c in by_len[10])
        assert min8 >= 33 and min10 >= 33
        sha = write_or_check_file(fname, render_graph_payload(N, edges), EXPECTED_SHA256_PREFIX[fname], overwrite)
        kind = "PURELY CUBIC" if d4 == 0 else f"d4={d4}"
        print(
            f"  [PASS] {fname:<22} | n={N}, m={len(edges)}, {kind:<12} | "
            f"direct C4=C8=0, min(C8_exp)={min8}, min(C10_exp)={min10}, min(C>=12_exp)>=36 | sha256={sha[:16]}..."
        )

    print(f"\nALL 4 RECORDS INDEPENDENTLY PROVEN IN {time.time() - t0:.2f}s!")


if __name__ == "__main__":
    main()
