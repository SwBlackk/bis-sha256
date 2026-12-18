import hashlib
from pathlib import Path
from sha256 import pad_message, sha256

TEST_DIR = Path("test_files")
TEST_DIR.mkdir(exist_ok=True)

cases = [
    ("empty.bin", b""),
    ("a55.bin", b"a" * 55),
    ("a56.bin", b"a" * 56),
    ("a64.bin", b"a" * 64),
]

for filename, data in cases:
    path = TEST_DIR / filename
    path.write_bytes(data)

    my_hash = sha256(data)
    ref_hash = hashlib.sha256(data).hexdigest()
    blocks = len(pad_message(data)) // 64
    status = "OK" if my_hash == ref_hash else "FAIL"

    print(f"{filename:10s} | {len(data):2d} Б | блоків: {blocks} | {status}")
    print(f"  мій    : {my_hash}")
    print(f"  hashlib: {ref_hash}")