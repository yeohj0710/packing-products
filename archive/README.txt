Packing products in a unit square
Public research notes, 20 December 2026 KST
Project and release by H. J. Yeo. Mathematical exploration, proofs, software,
review and exposition assisted by OpenAI Codex. The verification passes
were run within the same project. No external peer review or priority claim.
Original problem and benchmarks by Erich Friedman and contributors:
https://erich-friedman.github.io/mathmagic/1219.html

Archive index
tri = equilateral triangle constructions for n=5 through 30.
packing = 7 parallel squares and 12 recursively separable squares.
all12 = 12 parallel squares including non-slicing layouts.
lock = 13 parallel squares and larger lower bounds.
grid14 = 14 parallel squares and one missing tile.
plus = flexible and rigid maximizing configurations for m^2+1 and m^2+2.
circles, five, six, seven, eight, nine = disk product proofs for 3 to 9 disks.

Each original ZIP is preserved byte-for-byte. Extract each into a separate
directory named after its file stem. Read proof.md or the triangle README.
Use a disposable directory for programs that regenerate local files.
For supplemental checks, unpack audit.zip into a new folder.
Copy lock/data.json and tri/triangles.json into the same relative paths there
(or point check.py to the common parent of those two directories).
Run python -B check.py and python -B independent.py. For audit.py put the
contents of circles, five, six, seven, eight and nine respectively in directories
3, 5, 6, 7, 8 and 9 alongside it, then run python -B audit.py and node check_html.cjs.
Run Python without -O. The optional patch to grid14/dual.h explicitly rejects
negative weights. The guarded rerun reproduced all counts. The disk audit
links the ninth disk motion certificate to exact coordinate enclosures.
Read general.md, finite.md, disks.md, literature.md and the accompanying logs.
The 11 improvements are comparisons against displayed numbers, not a claim
about dates of discovery, earlier unpublished work or unrestricted optima.
