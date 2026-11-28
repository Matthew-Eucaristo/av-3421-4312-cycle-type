# Cycle Type Is a Graph Invariant for $\mathrm{Av}(3421, 4312)$

This repository contains a complete analytical proof of **Conjectures 8.3 and 8.5** from:

> Sean Mandrick, Bridget Eileen Tenner, and Vincent Vatter, *Reflections in graphs*, [arXiv:2611.33575](https://arxiv.org/abs/2611.33575) (November 2026).

## Problem Statement

For a permutation $`\pi \in S_n`$, its **inversion graph** $`G_\pi`$ has vertex set $`[n]`$ and an edge $`\{i, j\}`$ ($`i < j`$) whenever $`\pi(i) > \pi(j)`$. The **cycle type** $`\mathrm{ct}(\pi)`$ is the multiset of disjoint cycle lengths of $`\pi`$, $`c(\pi) = |\mathrm{ct}(\pi)|`$ is its number of cycles, and $`\ell'(\pi) = n - c(\pi)`$ is its reflection length.

In Section 8 of [arXiv:2611.33575](https://arxiv.org/abs/2611.33575), the authors verified through length $`n = 10`$ and conjectured:

- **Conjecture 8.3:** The number of permutation cycles (equivalently, reflection length) is a graph invariant for $`\mathrm{Av}(3421, 4312)`$.
- **Conjecture 8.5:** Cycle type is a graph invariant for $`\mathrm{Av}(3421, 4312)`$.

## Main Result (Analytical Proof for All $n \ge 1$)

**Theorem 1 (Conjecture 8.5).** *For all $`\sigma, \tau \in \mathrm{Av}(3421, 4312)`$, if $`G_\sigma \cong G_\tau`$, then $`\mathrm{ct}(\sigma) = \mathrm{ct}(\tau)`$.*

**Corollary 1 (Conjecture 8.3).** *For all $`\sigma, \tau \in \mathrm{Av}(3421, 4312)`$, if $`G_\sigma \cong G_\tau`$, then $`c(\sigma) = c(\tau)`$ and $`\ell'(\sigma) = \ell'(\tau)`$.*

The complete proof is in [`proof.tex`](proof.tex) and does not rely on computer assistance. Its structure is:

1. **Symmetries (Lemma 1):** $`\mathrm{Av}(3421, 4312)`$ is closed under inverse ($`\pi \mapsto \pi^{-1}`$) and reverse-complement ($`\pi \mapsto \pi^{\mathrm{rc}}`$), and all four symmetries $`\{\pi, \pi^{-1}, \pi^{\mathrm{rc}}, (\pi^{-1})^{\mathrm{rc}}\}`$ preserve both $`G_\pi`$ and $`\mathrm{ct}(\pi)`$.
2. **Stitching Lemma (Lemma 2):** If a contiguous block $`I = \{s+1,\dots,s+k\}`$ in $`\sigma`$ has pattern $`\alpha \in S_k`$ and position-to-value shift $`t - s \in \{-1, 0, +1\}`$, then replacing $`\alpha`$ by $`\beta \in S_k`$ preserves $`\mathrm{ct}(\sigma)`$ provided $`\mathrm{ct}(\beta) = \mathrm{ct}(\alpha)`$ (when $`t - s = 0`$), or provided the marked cycle type of $`\beta \ominus 1`$ (when $`t - s = +1`$) or $`1 \ominus \beta`$ (when $`t - s = -1`$) matches that of $`\alpha`$. Moreover, for a direct sum $`\alpha_1 \oplus \cdots \oplus \alpha_r`$, the marked cycle type of $`1 \ominus (\alpha_1 \oplus \cdots \oplus \alpha_r)`$ is completely symmetric in $`\alpha_1,\dots,\alpha_r`$.
3. **Marked Invariance on $`\mathrm{Av}(312, 3421)`$ (Lemma 3):** Every permutation in $`\mathrm{Av}(312)`$ is separable. By induction on the cograph $`G_\alpha`$, for all $`\alpha, \beta \in \mathrm{Av}(312, 3421)`$ with $`G_\alpha \cong G_\beta`$, both the length of the cycle containing $`1`$ in $`1 \ominus \alpha`$ and the multiset of all other cycle lengths agree with those of $`1 \ominus \beta`$ (and symmetrically for $`\alpha \ominus 1`$ on $`\mathrm{Av}(231, 4312)`$).
4. **Series Classification (Lemma 4):** Every skew-decomposable $`\sigma \in \mathrm{Av}(3421, 4312)`$ is one of: $`\delta_k`$, $`\iota_a \ominus \iota_b`$ ($`a, b \ge 2`$), $`1 \ominus \alpha \ominus 1`$ ($`\alpha`$ layered), or $`1 \ominus \alpha`$ / $`\alpha \ominus 1`$.
5. **Prime Shift Bound (Lemma 5):** In any inflation $`\sigma = \pi[\alpha_1,\dots,\alpha_m] \in \mathrm{Av}(3421, 4312)`$, every non-monotone block $`\alpha_i`$ (containing both $`12`$ and $`21`$) has at most one element strictly below and to its right ($`S_{\mathrm{below}}(i) \le 1`$) and at most one element strictly above and to its left ($`S_{\mathrm{above}}(i) \le 1`$), forcing its position-to-value shift to satisfy:

$$t_i - s_i = S_{\mathrm{below}}(i) - S_{\mathrm{above}}(i) \in \{-1, 0, +1\}.$$

6. **Modular Decomposition Induction (Theorem 1):** Parallel and series roots follow from induction, Lemma 3, and Lemma 4. At a prime root ($`m \ge 4`$), Gallai's theorem on unique transitive orientations of prime comparability graphs implies that after replacing $`\tau`$ by one of its four symmetries, $`\sigma = \pi[\alpha_1,\dots,\alpha_m]`$ and $`\tau = \pi[\beta_1,\dots,\beta_m]`$ share the same simple quotient $`\pi`$ with $`G_{\alpha_i} \cong G_{\beta_i}`$ for every $`i`$. Replacing $`\alpha_i`$ by $`\beta_i`$ one block at a time preserves the cycle type by Lemmas 2, 3, and 5.

## Computational Cross-Checks

The theorem is proved analytically above; the zero-dependency script [`verify.py`](verify.py) and unit test suite [`test_verify.py`](test_verify.py) provide independent finite cross-checks of each lemma and of small cases:

- Lemma 1 (symmetry closure and graph/cycle invariance): exhaustive for $`n = 1, \dots, 6`$.
- Lemma 2 (direct-sum stitching formula): 200 random direct sums.
- Lemma 3 (marked cycle-type invariance on $`\mathrm{Av}(312, 3421)`$): exhaustive for $`n = 1, \dots, 9`$ (all $`F_{2n-1}`$ permutations, up to $`1{,}597`$ at $`n = 9`$).
- Lemma 5 (prime shift bound): all valid non-monotone inflations of simple permutations of lengths $`4, 5, 6`$.
- Theorem 1 & Corollary 1: exhaustive check with exact graph isomorphism for $`n = 1, \dots, 7`$.

Run with warnings treated as errors:

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

## What Remains Open

The broader open questions in Section 8 of [arXiv:2611.33575](https://arxiv.org/abs/2611.33575) remain open, including Questions 8.1, 8.2, 8.4, 8.7, and 8.8 (in particular, a complete classification of all permutation classes---such as subclasses of $`\mathrm{Av}(4231)`$---on which cycle count or cycle type is a graph invariant).
