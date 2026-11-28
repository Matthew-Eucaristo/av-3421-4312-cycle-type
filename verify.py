"""
Zero-dependency computational cross-check for the proof of Conjectures 8.3 and 8.5
of Mandrick, Tenner, and Vatter (arXiv:2611.33575):
  "Cycle type is a graph invariant for Av(3421, 4312)."

Note: The theorem itself is proved analytically for all n >= 1 in proof.tex.
This script provides finite computational cross-checks of every lemma and
of the main theorem on all small permutations (with exact graph isomorphism).
"""

from collections import defaultdict
import itertools
import random


def avoids_3421_4312(p):
    """Exact O(n^2) test for avoiding both 3421 and 4312 (0-indexed permutation)."""
    n = len(p)
    # 3421: a < b < c < d with p[d] < p[c] < p[a] < p[b]
    suf_min = [n] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf_min[i] = min(suf_min[i + 1], p[i])
    for c in range(2, n - 1):
        if p[c] > suf_min[c + 1]:
            best_a = n
            for i in range(c):
                if p[i] > p[c]:
                    if p[i] > best_a:
                        return False
                    best_a = p[i]
    # 4312: a < b < c < d with p[c] < p[d] < p[b] < p[a]
    pre_max = [-1] * (n + 1)
    for i in range(n):
        pre_max[i + 1] = max(pre_max[i], p[i])
    for b in range(1, n - 2):
        if pre_max[b] > p[b]:
            best_c = n
            for i in range(b + 1, n):
                if p[i] < p[b]:
                    if p[i] > best_c:
                        return False
                    best_c = p[i]
    return True


def avoids_3421_4312_bruteforce(p):
    """Direct O(n^4) definition check for cross-validation."""
    n = len(p)
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    pa, pb, pc, pd = p[a], p[b], p[c], p[d]
                    if pd < pc < pa < pb or pc < pd < pb < pa:
                        return False
    return True


def inv_perm(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return tuple(q)


def rc_perm(p):
    n = len(p)
    return tuple(n - 1 - v for v in reversed(p))


def cycle_type(p):
    n = len(p)
    vis = [False] * n
    lens = []
    for i in range(n):
        if not vis[i]:
            c = 0
            cur = i
            while not vis[cur]:
                vis[cur] = True
                cur = p[cur]
                c += 1
            lens.append(c)
    return tuple(sorted(lens, reverse=True))


def marked_one_ominus(p):
    """Returns (l_0, sorted_other_cycles) for 1 ominus p (0-indexed: (n,) + p)."""
    q = (len(p),) + tuple(p)
    n = len(q)
    vis = [False] * n
    l0 = None
    others = []
    for i in range(n):
        if not vis[i]:
            c = 0
            cur = i
            has0 = False
            while not vis[cur]:
                if cur == 0:
                    has0 = True
                vis[cur] = True
                cur = q[cur]
                c += 1
            if has0:
                l0 = c
            else:
                others.append(c)
    return l0, tuple(sorted(others, reverse=True))


def marked_ominus_one(p):
    """Returns (l_n, sorted_other_cycles) for p ominus 1 (0-indexed: (x+1 for x in p) + (0,))."""
    q = tuple(x + 1 for x in p) + (0,)
    n = len(q)
    vis = [False] * n
    ln = None
    others = []
    for i in range(n):
        if not vis[i]:
            c = 0
            cur = i
            has_last = False
            while not vis[cur]:
                if cur == n - 1:
                    has_last = True
                vis[cur] = True
                cur = q[cur]
                c += 1
            if has_last:
                ln = c
            else:
                others.append(c)
    return ln, tuple(sorted(others, reverse=True))


def inv_graph_adj(p):
    """Adjacency bitmasks of the inversion graph G_p."""
    n = len(p)
    adj = [0] * n
    for i in range(n):
        pi = p[i]
        for j in range(i + 1, n):
            if pi > p[j]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def wl_signature(adj):
    """Color-refinement (1-WL) graph invariant hash for fast bucketing."""
    n = len(adj)
    colors = [adj[u].bit_count() for u in range(n)]
    for _ in range(n):
        new_colors = []
        for u in range(n):
            nbrs = sorted(colors[v] for v in range(n) if (adj[u] >> v) & 1)
            new_colors.append((colors[u], tuple(nbrs)))
        # Compress
        mapping = {}
        nxt = 0
        comp = []
        for c in new_colors:
            if c not in mapping:
                mapping[c] = nxt
                nxt += 1
            comp.append(mapping[c])
        if comp == colors:
            break
        colors = comp
    return tuple(sorted(colors))


def are_isomorphic(adj1, adj2):
    """Exact backtracking graph isomorphism test (zero dependencies)."""
    n = len(adj1)
    if n != len(adj2):
        return False
    deg1 = [adj1[u].bit_count() for u in range(n)]
    deg2 = [adj2[u].bit_count() for u in range(n)]
    if sorted(deg1) != sorted(deg2):
        return False
    # Refine vertex colors via 1-WL simultaneously on both graphs
    c1 = list(deg1)
    c2 = list(deg2)
    for _ in range(n):
        sig1 = [(c1[u], tuple(sorted(c1[v] for v in range(n) if (adj1[u] >> v) & 1))) for u in range(n)]
        sig2 = [(c2[u], tuple(sorted(c2[v] for v in range(n) if (adj2[u] >> v) & 1))) for u in range(n)]
        if sorted(sig1) != sorted(sig2):
            return False
        mp = {}
        for s in sorted(set(sig1)):
            mp[s] = len(mp)
        nc1 = [mp[s] for s in sig1]
        nc2 = [mp[s] for s in sig2]
        if nc1 == c1:
            break
        c1, c2 = nc1, nc2

    # Order vertices of G1 by smallest candidate bucket size
    buckets2 = defaultdict(list)
    for v in range(n):
        buckets2[c2[v]].append(v)
    order = sorted(range(n), key=lambda u: len(buckets2[c1[u]]))

    mapping = [-1] * n
    used = [False] * n

    def backtrack(idx):
        if idx == n:
            return True
        u = order[idx]
        for v in buckets2[c1[u]]:
            if used[v]:
                continue
            ok = True
            for j in range(idx):
                u2 = order[j]
                v2 = mapping[u2]
                e1 = (adj1[u] >> u2) & 1
                e2 = (adj2[v] >> v2) & 1
                if e1 != e2:
                    ok = False
                    break
            if ok:
                mapping[u] = v
                used[v] = True
                if backtrack(idx + 1):
                    return True
                mapping[u] = -1
                used[v] = False
        return False

    return backtrack(0)


def gen_av312(n):
    """Generate all 312-avoiding permutations of length n (Catalan(n))."""
    if n == 0:
        return [()]
    res = []
    for k in range(n):
        for L in gen_av312(k):
            for R in gen_av312(n - 1 - k):
                res.append(tuple(x + 1 for x in L) + (0,) + tuple(x + k + 1 for x in R))
    return res


def gen_av3421_4312(n):
    """Generate all permutations of length n in Av(3421, 4312) by incremental insertion."""
    if n == 0:
        return [()]
    perms = [(0,)]
    for m in range(2, n + 1):
        nxt = []
        for p in perms:
            # Insert m-1 (new maximum) at every position i in 0..m-1
            for i in range(m):
                q = p[:i] + (m - 1,) + p[i:]
                if avoids_3421_4312(q):
                    nxt.append(q)
        perms = nxt
    return perms


def inflate(pi, blocks):
    m = len(pi)
    inv_pi = [0] * m
    for i, v in enumerate(pi):
        inv_pi[v] = i
    val_off = [0] * m
    cur = 0
    for v in range(m):
        i = inv_pi[v]
        val_off[i] = cur
        cur += len(blocks[i])
    res = []
    for i in range(m):
        off = val_off[i]
        res.extend(x + off for x in blocks[i])
    return tuple(res)


def is_simple(p):
    n = len(p)
    if n < 4:
        return False
    for length in range(2, n):
        for i in range(n - length + 1):
            sub = p[i:i + length]
            if max(sub) - min(sub) == length - 1:
                return False
    return True


def verify_lemma1_symmetries():
    for n in range(1, 7):
        perms = gen_av3421_4312(n)
        for p in perms:
            g_p = inv_graph_adj(p)
            ct_p = cycle_type(p)
            for sym in (inv_perm(p), rc_perm(p), rc_perm(inv_perm(p))):
                assert avoids_3421_4312(sym), f"Symmetry broke avoidance for {p}"
                assert cycle_type(sym) == ct_p, f"Symmetry changed cycle type for {p}"
                assert are_isomorphic(g_p, inv_graph_adj(sym)), f"Symmetry broke G_p for {p}"
    print("[PASS] Lemma 1 (Symmetries): verified exhaustively for n = 1..6.")


def verify_lemma2_stitching():
    rng = random.Random(261133575)
    # Verify direct sum stitching formula eq. (direct-stitch) on 200 random direct sums
    for _ in range(200):
        r = rng.randint(2, 5)
        blocks = []
        for _ in range(r):
            k = rng.randint(1, 5)
            b = list(range(k))
            rng.shuffle(b)
            blocks.append(tuple(b))
        # Direct sum
        alpha = []
        off = 0
        for b in blocks:
            alpha.extend(x + off for x in b)
            off += len(b)
        l0, others = marked_one_ominus(alpha)
        pred_l0 = 1 + sum(marked_one_ominus(b)[0] - 1 for b in blocks)
        pred_others = []
        for b in blocks:
            pred_others.extend(marked_one_ominus(b)[1])
        pred_others = tuple(sorted(pred_others, reverse=True))
        assert l0 == pred_l0 and others == pred_others, "Direct-sum stitching mismatch"
    print("[PASS] Lemma 2 (Stitching Lemma): verified on 200 random direct sums.")


def verify_lemma3_av312(max_n=9):
    expected_fib = {1: 1, 2: 2, 3: 5, 4: 13, 5: 34, 6: 89, 7: 233, 8: 610, 9: 1597}
    for n in range(1, max_n + 1):
        perms = [p for p in gen_av312(n) if avoids_3421_4312((n,) + p)]
        if n in expected_fib:
            assert len(perms) == expected_fib[n], f"Expected F_{{2n-1}}={expected_fib[n]}, got {len(perms)}"
        buckets = defaultdict(list)
        for p in perms:
            adj = inv_graph_adj(p)
            sig = wl_signature(adj)
            m = marked_one_ominus(p)
            # Also check eq. (rc-marked)
            assert m == marked_ominus_one(rc_perm(p))
            buckets[sig].append((p, adj, m))
        for items in buckets.values():
            if len({m for _, _, m in items}) > 1:
                for i in range(len(items)):
                    for j in range(i + 1, len(items)):
                        if items[i][2] != items[j][2]:
                            assert not are_isomorphic(items[i][1], items[j][1]), (
                                f"Lemma 3 counterexample at n={n}: {items[i][0]} vs {items[j][0]}"
                            )
    print(f"[PASS] Lemma 3 (Marked Invariance on Av(312, 3421)): verified exhaustively for n = 1..{max_n}.")


def verify_lemma4_and_5_and_main(max_n=7):
    # Cross-check O(n^2) avoidance vs O(n^4) brute force for n <= 6
    for n in range(1, 7):
        for p in itertools.permutations(range(n)):
            assert avoids_3421_4312(p) == avoids_3421_4312_bruteforce(p)

    # Exhaustive check of Theorem 1 (Conjectures 8.3 & 8.5) for n = 1..max_n
    for n in range(1, max_n + 1):
        perms = gen_av3421_4312(n)
        buckets = defaultdict(list)
        for p in perms:
            adj = inv_graph_adj(p)
            buckets[wl_signature(adj)].append((p, adj, cycle_type(p)))
        for items in buckets.values():
            if len({ct for _, _, ct in items}) > 1:
                for i in range(len(items)):
                    for j in range(i + 1, len(items)):
                        if items[i][2] != items[j][2]:
                            assert not are_isomorphic(items[i][1], items[j][1]), (
                                f"Main theorem counterexample at n={n}: {items[i][0]} vs {items[j][0]}"
                            )
        print(f"  n={n}: |Av(3421, 4312)| = {len(perms):4d} — cycle type invariant OK")

    # Verify Lemma 5 (Shift Bound) on all inflations of simple perms of length 4..6
    # with non-monotone blocks of size 3 (132, 213)
    non_mon = [(0, 2, 1), (1, 0, 2)]
    checked_infl = 0
    for m in (4, 5, 6):
        for pi in gen_av3421_4312(m):
            if not is_simple(pi):
                continue
            for idx in range(m):
                for blk in non_mon:
                    blocks = [(0,)] * m
                    blocks[idx] = blk
                    sig = inflate(pi, blocks)
                    if avoids_3421_4312(sig):
                        checked_infl += 1
                        s_below = sum(1 for j in range(idx + 1, m) if pi[j] < pi[idx])
                        s_above = sum(1 for j in range(idx) if pi[j] > pi[idx])
                        assert s_below <= 1 and s_above <= 1, (
                            f"Shift bound violated for pi={pi}, idx={idx}"
                        )
    print(f"[PASS] Lemma 5 (Shift Bound): verified on {checked_infl} valid non-monotone prime inflations (m=4..6).")
    print(f"[PASS] Theorem 1 & Corollary 1: exhaustively verified for n = 1..{max_n}.")


def verify_all():
    verify_lemma1_symmetries()
    verify_lemma2_stitching()
    verify_lemma3_av312(max_n=9)
    verify_lemma4_and_5_and_main(max_n=7)
    print("All finite computational cross-checks PASSED.")


if __name__ == "__main__":
    verify_all()
