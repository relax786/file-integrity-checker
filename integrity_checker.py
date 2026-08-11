import argparse
import hashlib
from pathlib import Path

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()

def main():
    parser = argparse.ArgumentParser(
        description="Calculate and verify a file's SHA-256 hash."
    )

    parser.add_argument("file", help="Path to the file")
    parser.add_argument(
        "--expected",
        help="Expected SHA-256 hash for verification",
        default=None
    )

    args = parser.parse_args()
    file_path = Path(args.file)

    if not file_path.is_file():
        print("Error: file does not exist.")
        return

    file_hash = calculate_hash(file_path)

    print(f"File: {file_path}")
    print(f"SHA-256: {file_hash}")

    if args.expected:
        if file_hash.lower() == args.expected.lower():
            print("Result: file matches the expected hash.")
        else:
            print("Result: file has changed.")

if __name__ == "__main__":
    main()
