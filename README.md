# Removing the exceptional ratios in Delsarte's two-radius theorem

**Letian Cheng · Research draft, version 2 · 17 December 2026**

[Read the eight-page paper](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

A harmonic function agrees with its average over every sphere centred at each point. How many radii must we test to recover this property? Delsarte's classical two-radius theorem allowed possible exceptions depending on the ratio of the radii.

## Results in this draft

- **Spherical averages in every dimension $d\ge2$.** Let $a,b$ be any distinct positive radii. If a continuous function on all of $\mathbb R^d$ agrees at every centre with its spherical averages at both radii, then it is harmonic. No growth assumption is needed.
- **Solid-ball averages in every dimension $d\ge2$.** The analogous conclusion holds for averages over the interiors of balls. This follows by projecting spherical measure from two dimensions higher.
- **A stronger property of Bessel functions.** For $m=d/2$ with integer $d\ge2$, put $U_m(w)={}_0F_1(\,;m;-w/4)$. On each open ray from zero, the modulus of $U_m$ has positive outward derivative wherever it is at least one. Thus it attains each level $M\ge1$ at most once on the ray.
- **A sharp threshold for two averaging equations.** Write $M_r$ for the spherical or solid-ball averaging operator. If $M_a f=\eta f$ and $M_b f=\theta f$ with $|\eta|=|\theta|\ge1$, a nonzero continuous solution on the whole space forces $\eta=\theta=1$. For every smaller common modulus there are choices of radii and multipliers with a nonzero solution.

In dimensions four and higher the proof uses a positive spherical integral on one family of parabolas and a differential equation to propagate an estimate along a ray. The key comparison is made only at points whose modulus is at least as large as at any earlier point on the ray.

## Historical scope

Delsarte's original note appeared in 1958. See [Delsarte and Lions (1959)](https://doi.org/10.1007/BF02565907) and [Delsarte's 1961 lectures, Part III, sections 3–4](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr22.pdf). In particular, [the discussion of hypothesis (H)](https://github.com/SrirangaDigital/TIFR/blob/20f4163bc01822b1fc78cdb336bba14abb2560b0/Lectures-on-Mathematics/tifr22/chapter8.tex#L510-L550) describes the exceptional-pair question and the spectral criterion.

Delsarte treated dimension three. [Guo, Hu and Yin](https://arxiv.org/abs/2612.11734) give a proof of the planar assertion for $J_0$. Their work and the associated [Lean project](https://github.com/Theophilus1030/bessel-ray-uniqueness) concern the planar case. Section 6 gives separate proofs of the stronger modulus estimate in dimensions two and three. No recent preprint is used as a hypothesis.

## Changes since [version 1](https://github.com/LetianCheng-Math/delsarte-two-radius/tree/6bc079c5988d12f0a979c168d17694e21c6525f9)

Version 1 treated spheres in dimensions four and higher, and balls in dimensions two and higher. The revision includes the low-dimensional estimates, the sharp result for equal-modulus multipliers, and a derivation of the reduction to [Schwartz's one-dimensional spectral synthesis theorem](https://doi.org/10.2307/1969386). Sections 2–5 give more detail on the maximum argument and the transfer from the parabola.

## Verification

Run `python verify.py` with Python 3.10 or later. Only the standard library is needed. The script checks algebraic identities, dimension-dependent constants and the 18 rational lower bounds used for the first Bessel zero. The analytic arguments are in the paper and have not been formalized in Lean.

Run `pdflatex paper.tex` twice to typeset the text. The distributed PDF has additional running headers and page numbers.

**Status.** The draft awaits independent review. No priority claim is made.
