from arithmetic_expressions import *
from arithmetic_parser import *
    


if __name__ == "__main__":
    print("Welcome to my calculator! Ctrl + D to exit")
    env = {}
    while True:
        try:
            n = input("")
            if not n: continue
            res = parser.parse(n, lexer=lexer)
            if res:
                print(res.eval(env))
        except EOFError:
            print("Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
