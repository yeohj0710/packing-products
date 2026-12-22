# From sliding squares to rigid tilings

**These results are now also in [ai-found-math](https://github.com/yeohj0710/ai-found-math)**, one place for all 31 AI-found studies, with a status table for each. The proofs were found by an AI, GPT-6.3 Astra. No human expert has reviewed them. This repository stays as the original record.

Related preprint on the sum of side lengths (21 December 2026) | [One tilted square and the sum of side lengths](side-sum/README.md).

**Ten squares can slide. Eleven have only eight winning layouts. Why?**

[Try the puzzle](https://yeohj0710.github.io/packing-products/?lang=en) · [한국어 체험](https://yeohj0710.github.io/packing-products/) · [한국어 해설](README.ko.md) · [Illustrated paper (PDF)](paper/packing.pdf) · [한국어 논문](paper/packing-ko.pdf) · [LaTeX](paper/packing.tex)

H. J. Yeo  
College of Pharmacy, Yonsei University, Incheon, Republic of Korea  
20 December 2026 · Preprint · No external peer review

![Two layouts for ten squares and an optimal layout for eleven. A piece in the middle drawing can slide.](paper/trays.png)

Imagine a tray 24 units wide. Put in a fixed number of squares. Choose their sizes, keep the edges parallel to the tray and allow no overlap. **Multiply one side length from every piece. The largest product wins.**

In **A**, eight squares have side 8 and two have side 4. In **B**, six have side 8 and four have side 6. Cancel the six common pieces. The remaining factors give 8 × 8 × 4 × 4 = 1,024 versus 6 × 6 × 6 × 6 = 1,296. **B covers less of the tray and scores 26.6% more.** Slide the marked piece and it still wins.

Now try **C**. There are eleven pieces. Every winning layout fills the tray. The small squares must form an L or a T, each in four orientations. These eight layouts exhaust the possibilities.

![The eight optimal layouts of eleven squares in a fixed square.](paper/eight.png)

## What the proof adds

A drawing tells us what score is possible. A proof must also rule out every higher score. A classification goes one step further and describes **every tie**. The conclusion holds for every square starting grid with at least two pieces per row.

| Starting grid | One extra piece | Two extra pieces |
|---|---|---|
| 3 × 3 | 10 pieces, infinitely many winners in 6 families | 11 pieces, 8 layouts |
| 8 × 8 | 65 pieces, infinitely many winners in 16 families | 66 pieces, 28 layouts |
| m × m | 2m continuous families, each of dimension m² + 1 | 4(m − 1) isolated layouts |

Pieces have no labels. A rotation or reflection of the whole arrangement counts separately when it changes the layout. Arbitrarily tilted pieces fall outside the theorem.

**Reading guide.** Pages 1 and 2 give the puzzle and the visual argument. Page 3 states both formulas. Pages 4–6 prove the classification. Pages 7 and 8 count grid positions and extend the result to other scoring rules.

[Erich Friedman's Math Magic](https://erich-friedman.github.io/mathmagic/1219.html) gives the original problem and early examples. [Baek, Koizumi and Ueoro](https://arxiv.org/abs/2411.07274) proved the side-sum bound. The first product formula follows quickly from it and a monotone subsequence. The main arguments here concern the second product bound and the full sets of maximizers. We make no priority claim.

## Reproduce the finite checks

From the repository root, with Python 3.10 or later and no dependencies, run

```sh
python -B verify.py
```

The script checks the original manifest, product examples, algebraic identities, finite permutation tests, grid counts, eight square constructions, 26 triangle layouts and a seven-disk decimal calculation. It does not re-prove the continuous theorem or run every computer-assisted proof. [Detailed instructions and limitations](REPRODUCE.md).

| Material | Location |
|---|---|
| Main article, figures and source | [paper](paper/) |
| Original mathematical argument and runnable checks | [plus](plus/proof.md) |
| 12 original research bundles and a separate audit | [archive](archive/README.txt) |
| 11 feasible improvements over displayed benchmark values | [comparison table](benchmarks/products.csv) and [diagrams](benchmarks/) |
| Bilingual interactive example | [standalone HTML](docs/index.html) |
| Public record and earlier literature review | [record](https://sq12lab.vercel.app/record) and [review](https://sq12lab.vercel.app/literature) |

The benchmark improvements are separate from the infinite families. They establish attainable scores, with some comparisons based on rounded published entries. See the individual notes for the scope of any optimality proof.

[Research window and usage data](METHODS.md) cover the original twelve bundles, with a four-hour upper bound including interleaved work.

## Attribution and corrections

H. J. Yeo directed the project. OpenAI Codex contributed substantially to exploration, proofs, code, illustrations and writing. Claude reviewed earlier proof notes. The author affiliation identifies the author only. Please report a gap with the page, claim and a counterexample or missing step in [Issues](https://github.com/yeohj0710/packing-products/issues).

## License

Papers, text and figures: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE). Exceptions: [NOTICE](NOTICE.md). You may use, correct and extend any of this, as long as you credit HyeongJun Yeo (H. J. Yeo), College of Pharmacy, Yonsei University, and link to the original.

**Suggested citation**  
H. J. Yeo (2026). *From sliding squares to rigid tilings. Maximizing the product of side lengths in a square*. [Preprint and companion materials, v1.1.0](https://github.com/yeohj0710/packing-products/releases/tag/v1.1.0).
