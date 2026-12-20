Math Magic, December 2019 | Packing products in a unit square
H. J. Yeo, College of Pharmacy, Yonsei University, Incheon, Republic of Korea
With assistance from OpenAI Codex
https://erich-friedman.github.io/mathmagic/1219.html

Each file shows one feasible packing. P is the product of the side lengths,
one per shape. Products below are rounded to 12 significant digits.
The figures use the filenames from the December 2019 table. White areas
inside the border are empty. Equal side lengths share a fill color.

File        Shape                     n       P
7.gif       Squares                   7       5.24562773286e-4
12.gif      Squares                  12       1.46398444628e-7
13.gif      Squares                  13       3.05503111443e-8
19.gif      Squares                  19       3.12828211186e-13
21.gif      Squares                  21       6.05707717097e-15
22.gif      Squares                  22       8.73695507573e-16
28.gif      Squares                  28       2.47537969905e-21
30.gif      Squares                  30       3.03726149584e-23
t5.gif      Equilateral triangles     5       5.78224385540e-2
t6.gif      Equilateral triangles     6       2.13170540336e-2
t12.gif     Equilateral triangles    12       1.48886624071e-5

These are construction values, with no claim of unrestricted optimality.
The CSV compares square products with the exact formulas on the page and
triangle products with the printed decimals, as viewed on 20 December 2026.
For 7 squares, P = 432/823543. For 12 squares, P = a^6 b^4 c^2, with
a = (7 - sqrt(13))/12, b = 1/2 - a, and c = (1 - a)/2.

Reproduction
https://sq12lab.vercel.app/packing  (7 squares, reflected vertically)
https://sq12lab.vercel.app/all12    (12 squares)
https://sq12lab.vercel.app/evidence/lock.zip
  data.json, sample in each entry for 13, 19, 21, 22, 28 and 30 squares.
  For n = 13 this uses the rational sample, not the exact maximizing root.
https://sq12lab.vercel.app/evidence/tri.zip
  triangles.json, cases for 5, 6 and 12 equilateral triangles.
https://sq12lab.vercel.app/record
