# cdc

Complex Desktop Calculator or cdc is a simplified version of `dc` that works with both real and complex numbers by evaluating expressions in reverse Polish notation (RPN).
This project implements the use of strict Test-Driven Development (TDD).

The project was built by Cyrus Fung and Qiuyu Huang in the scope of ECSE 428 - Software Engineering Practice at McGill University, taught by Prof. Robert Sabourin.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate

pip install -e .                    # to run cdc
pip install -e ".[dev]"             # to install pytest
```

## Usage

The implemented keywords are:
- `PUSH`
- `POP`
- `ADD`
- `SUB`
- `MUL`
- `DIV`
- `DEL`

Example of usage:
```bash
source .venv/bin/activate

cdc push 3+j4 push 1-j2 add pop     # Output: "4 + j2"
cdc push 3+j4 push 1-j2 sub pop     # Output: "2 + j6"
cdc push 1+j2 push 3-j4 mul pop     # Output: "11 + j2"
cdc push 8 push 2 div pop           # Output: "4 + j0"
cdc push 1 push 2 delete pop        # Output: "1 + j0"
```
