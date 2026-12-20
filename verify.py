"""Run the finite companion checks with Python 3.10+ (standard library)."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from zipfile import ZipFile
import sys

if not __debug__:
    raise SystemExit("Assertions are required. Disable -O, -OO and PYTHONOPTIMIZE.")

root = Path(__file__).resolve().parent
archive = root / "archive"
manifest = (archive / "SHA256SUMS").read_text().splitlines()
if len(manifest) != 14:
    raise SystemExit("Expected 12 research bundles, audit.zip and README.txt")
for line in manifest:
    expected, filename = line.split("  ")
    if sha256((archive / filename).read_bytes()).hexdigest() != expected:
        raise SystemExit(f"Archive mismatch: {filename}")
print("14 files match the original manifest.", flush=True)
with ZipFile(archive / 'plus.zip') as z:
    for file in ('check.py', 'scan.py', 'proof.md'):
        if z.read(file) != (root / 'plus' / file).read_bytes():
            raise SystemExit(f"Working copy differs: {file}")

for file in ("plus/check.py", "plus/scan.py", "checks/benchmarks.py",
             "checks/seven/radicals.py"):
    print(f"\n{file}", flush=True)
    run([sys.executable, "-B", str(root / file)], cwd=root, check=True)
print("\nAll finite companion checks passed.")
