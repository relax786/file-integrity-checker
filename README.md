# File Integrity Checker

A beginner-friendly Python tool that calculates and verifies SHA-256
file hashes.

## Features

- Calculates SHA-256 hashes
- Verifies whether a file has changed
- Uses only Python standard-library modules
- Runs locally from the command line

## Requirements

- Python 3.8 or newer

## Usage

Calculate a hash:

```bash
python integrity_checker.py sample.txt
```

Verify a hash:

```bash
python integrity_checker.py sample.txt --expected YOUR_HASH_HERE
```

## Learning purpose

This project demonstrates:

- File handling
- SHA-256 hashing
- Command-line arguments
- Basic error handling
