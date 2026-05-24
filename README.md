# BitDrop Collapse Engine

BitDrop is a lightweight, rule‑driven bit‑pattern collapse system designed for
high‑speed, reversible compression of binary data. It works by scanning for
frequent bit‑patterns and replacing them with compact tagged forms defined in a
rule set.

This repository contains:

- The BitDrop reference implementation
- Versioned rule sets (v4, v5)
- Round‑trip tests
- Example CLI tools

BitDrop is not a general‑purpose compressor. It is intended as a building block
inside larger compression pipelines.

## Features

- Rule‑driven collapse engine
- Fully reversible transforms
- JSON‑based rule sets
- Deterministic output
- Pure Python reference implementation

## Install

Clone the repository, navigate into the folder, then install locally:

pip install .

For development mode (editable install):


pip install -e .

## Usage

```python
from bitdrop.collapse_engine import BitDropEngine

engine = BitDropEngine("rules/v5_rules.json")

result = engine.compress(b"hello world")
restored = engine.decompress(result)
