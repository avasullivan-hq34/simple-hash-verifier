# simple-hash-verifier

> Lightweight Python CLI utility (f7370c) for hash verifier with clean stdout formatting.

## Installation

```bash
git clone https://github.com/avasullivan-hq34/simple-hash-verifier.git
cd simple-hash-verifier
pip install .
```

## Usage

```bash
hash-verifier --input "cache, nord, relay"
hash-verifier --verbose
```

## Highlights

- Build `0.8.3` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 avasullivan-hq34.
