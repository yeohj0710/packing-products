# Reproducing the results

The continuous argument is in [the article](paper/packing.pdf). The checks below concern finite examples, identities and data integrity. They require Python 3.10 or later with the standard library. Leave assertions enabled.

```sh
python -B verify.py
```

| Check | Expected evidence |
|---|---|
| Archive | All 14 manifest entries match. The two main check scripts and proof match the timestamped plus.zip. |
| [Product checks](plus/check.py) | Eight exact products, algebraic identities for m from 2 to 1,000, 41,160 permutation tests counted across three sizes, transfer counts and small placements. |
| [Grid scan](plus/scan.py) | Searches side multisets and placements on specified integer grids. For 10 pieces in a box of side 12 it finds 380 winners. For 11 in a box of side 8 it finds 8. |
| [Benchmark checks](checks/benchmarks.py) | Feasibility for eight square layouts and 26 triangle layouts, including 4,485 triangle pairs. Compares against the benchmark snapshot. The 12-square witness is rational and a separate radical bound certifies the gain. |
| [Seven disks](checks/seven/radicals.py) | Compares five strings of 1,000 decimal places against the closed form. It does not evaluate the full optimality certificate. |

## Original bundles

[archive/README.txt](archive/README.txt) indexes the 12 original research bundles and audit.zip. Use a separate scratch folder for each extracted bundle. Follow each proof's individual instructions for extended checks, which may require C++ or Node.js. The archive preserves original bytes. Some of the early notes are in Korean. [Further audit notes](https://sq12lab.vercel.app/disks) discuss the computer-assisted arguments.

**Caution.** In the historical seven.zip, radicals.py relies on a Python assertion for its final comparison. Optimized Python removes that assertion, so its success message can be misleading. Use the guarded copy in checks/seven here. Never use -O, -OO or PYTHONOPTIMIZE for verification. The grid14 nonnegativity check is documented in audit.zip. The quick command does not rerun the full disk or finite square certificates.

## Timestamp

The FreeTSA response concerns the original manifest, which predates this article. Verify the CA against [FreeTSA](https://www.freetsa.org/index_en.php) independently before relying on it. In the archive directory, with OpenSSL installed, run

```sh
openssl ts -verify -data SHA256SUMS -in manifest.tsr -CAfile cacert.pem -untrusted tsa.crt
openssl ts -reply -in manifest.tsr -text
```

A timestamp can establish that the digest existed by that time. It cannot establish authorship, mathematical correctness, priority or the date of public access.

## Build and read

Run `tectonic paper/packing.tex` from the root. All figures use TikZ inside the source. The build may fetch standard TeX packages. The PDF has eight pages. The two PNG files in paper are previews of Figures 1 and 3.

For Korean, obtain the static Pretendard Regular and Bold OTF files from the [Pretendard project](https://github.com/orioncactus/pretendard). Place Pretendard-Regular.otf and Pretendard-Bold.otf in paper/fonts/ and run `tectonic paper/packing-ko.tex`. The prebuilt PDFs embed the fonts. Both editions have the same eight-page structure.

Open docs/index.html directly for Korean or append `?lang=en` for English. The example uses inline SVG and JavaScript. It works offline with fallback fonts. The web version optionally loads the Pretendard stylesheet from jsDelivr.
