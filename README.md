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
- advanced AST tooling (`:ast`, `:simplify`) with constant folding and algebraic simplifications

Evaluation is based on an AST defined in `arithmetic_expressions.py`, a lexer in `arithmetic_lexer.py`, and a parser in `arithmetic_parser.py`.

## Usage 

```shell
python main.py
```

Inside the REPL:

- `:help` shows all commands
- `:ast <expr>` prints the parsed AST in prefix form
- `:simplify <expr>` prints original AST, simplified AST, and evaluated result
- `:env` prints current variable bindings

## Acknowledgments

This work was completed under the guidance of:
- JOUVELOT Pierre
- HERMANT Olivier