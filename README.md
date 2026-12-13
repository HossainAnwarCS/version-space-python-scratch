# Version Space Learning from Scratch

## What is Version Space?

Version space is the set of all hypotheses that are consistent with the observed training data.

The algorithm starts with all possible hypotheses and gradually eliminates those that incorrectly classify positive or negative training examples.

In this implementation, hypotheses are represented using binary strings:

- `1` represents a required attribute (constant).
- `0` represents an unrestricted attribute (variable).

The learning process continues until only consistent hypotheses remain.

This project implements version space learning from scratch using Python, without external machine learning libraries.

## How to Use

### Requirements

- Python 3
- No external dependencies

### Run the algorithm

```bash
python version_space.py
```

### Run the unit tests

```bash
python -m unittest -v
```

### Expected Result

```text
Final: ['001']
```

The final hypothesis `001` indicates that large objects are classified as positive, regardless of their shape or color.