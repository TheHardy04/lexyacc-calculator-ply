# Calculator

> [!note]
> This project was developed as part of the Computational Theory course in the ESILV Research Track.
> For this reason, there is no licence for this repository.

Small Python calculator based on PLY (`lex`/`yacc`).

Main features:
- arithmetic expressions with `+`, `-`, `*`, `/`, `^`
- integer and decimal numbers
- parentheses and implicit multiplication (`2pi`, `x(x)`, `(a+b)(c+d)`)
- variables and assignments (`x = 2`, `3 + x`)
- functions `sin`, `cos`, `log`, `exp`, `sqrt`
- reserved constant `pi`

Evaluation is based on an AST defined in `arithmetic_expressions.py`, a lexer in `arithmetic_lexer.py`, and a parser in `arithmetic_parser.py`.

## Usage 

```shell
python main.py
```

## Acknowledgments

This work was completed under the guidance of:
- JOUVELOT Pierre
- HERMANT Olivier