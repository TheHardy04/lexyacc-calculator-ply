from arithmetic_expressions import *
from arithmetic_parser import *


def _print_help() -> None:
    print("Commands:")
    print("  :help                 Show this help")
    print("  :ast <expr>           Parse and print AST")
    print("  :simplify <expr>      Print original/simplified AST and simplified value")
    print("  :env                  Show currently defined variables")
    print("  :quit                 Exit")


if __name__ == "__main__":
    print("Welcome to my calculator! Ctrl + D to exit")
    print("Type :help for advanced commands")
    env = {}
    while True:
        try:
            n = input("")
            line = n.strip()
            if not line:
                continue

            if line == ":help":
                _print_help()
                continue
            if line == ":quit":
                print("Goodbye!")
                break
            if line == ":env":
                print(env if env else "{}")
                continue

            if line.startswith(":ast "):
                expr = line[len(":ast "):].strip()
                res = parser.parse(expr, lexer=lexer)
                if res:
                    print(res.to_ast())
                continue

            if line.startswith(":simplify "):
                expr = line[len(":simplify "):].strip()
                res = parser.parse(expr, lexer=lexer)
                if res:
                    simplified = res.simplify()
                    print(f"AST:        {res.to_ast()}")
                    print(f"Simplified: {simplified.to_ast()}")
                    print(f"Value:      {simplified.eval(env)}")
                continue

            res = parser.parse(line, lexer=lexer)
            if res:
                print(res.eval(env))
        except EOFError:
            print("Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
