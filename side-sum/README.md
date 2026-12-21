# One tilted square and the sum of side lengths

H. J. Yeo, College of Pharmacy, Yonsei University

21 December 2026. AI-assisted preprint, no external peer review.

[Illustrated note (PDF)](SideSum-EN-HJ-Yeo.pdf) | [LaTeX source](SideSum-EN-HJ-Yeo.tex) | [Exact checks](check_sum.py)

For $k^2+1$ squares in a unit square, the parallel maximum of the sum of their side lengths is $k$. Suppose the angle of one piece is specified in advance. Can we still beat $k$ while keeping all the other pieces parallel? Positions and sizes are allowed to change.

* For each $k\ge4$, every sufficiently small positive angle works. For fixed $k$, the gain of the first construction is $(k-3)\theta^2/(2k^2)+O_k(\theta^3)$ in radians.
* For $k\ge16$, every prescribed angle between 0 and 45 degrees works, excluding zero and including 45 degrees. Sections 3 and 4 cover slopes on either side of $1/2$. They overlap at that slope. No continuous motion between the two layouts is assumed.
* If $f(n)$ allows arbitrary orientations, the first construction yields $\liminf_{k\to\infty} k(f(k^2+1)-k)\ge19208/1589345>0.012$. This is a lower bound.

**Ten squares remain a separate question.** Section 5 treats a restricted arrangement. Our [grid obstruction](ten/README.md) and [sharp four-chain bound](ten/four/README.md) imply that a one-tilt improvement requires a tilted side strictly between 1/6 and 0.573. The general ten-square question and the least threshold for the all-angle statement remain open in our work.

The [boundary estimates for arbitrary rotations](ten/walls/README.md) restrict the four smallest angles for ten pieces. For large grids they also give a lower bound on how many pieces must lie nearly parallel and close to the walls.

## Attribution and comparison

| Source | What was already known or reported |
| --- | --- |
| [Baek, Koizumi and Ueoro, Theorem 1.1](https://arxiv.org/abs/2411.07274) | The parallel optimum for every count. |
| [Conner Silverstein with Claude Opus 5](https://github.com/Sprite143/erdos-106-counterexample/blob/main/CONSTRUCTION.md) and [the original claim](https://www.erdosproblems.com/forum/thread/106/proof-claims) | A rational seventeen-square counterexample. Setting $k=4$ and $\tan(\theta/2)=1/16$ in our first construction recovers it. |
| [Singh](https://arxiv.org/abs/2601.22163) and [the problem record](https://www.erdosproblems.com/106) | Corner embedding propagates the strict improvement to every $k\ge4$ at the original angle. |
| [John W. G. Seamons](https://zenodo.org/records/21938978) | An independent 26-square example and a report of a fixed-angle family for $k\ge5$. |
| [Bojan Bašić, reported by Stijn Cambie](https://www.erdosproblems.com/forum/thread/106#post-8433) | A two-row construction at 45 degrees for $k=16$. Section 4 recovers this endpoint. |

This note gives explicit angle-dependent deformations and interval proofs. The original counterexample, its extension by embedding, and the 45-degree endpoint belong to the prior work above. We make no claim of priority. Searches included the Erdős Problems discussion and proof comments, arXiv, OpenAlex, Zenodo, GitHub and public problem indexes through 21 December 2026. Unindexed or unpublished work may overlap.

## Reproduction

Run `python check_sum.py` with Python 3 and assertions enabled. No packages or network access are required. The checker tests containment and separation for every pair in 20 examples, including both constructions at the common endpoint and the embedded two-row pattern. The expected total is 294,380 pair checks. These finite tests complement the proofs for continuous intervals.

H. J. Yeo directed the project. OpenAI Codex developed the extensions of the cited constructions, mathematical arguments, code, figures and text. The paper concerns a different objective from the [product paper](../README.md).
