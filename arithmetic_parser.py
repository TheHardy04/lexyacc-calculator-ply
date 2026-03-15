from arithmetic_expressions import (
    Litteral,
    VarExpr,
    AssignExpr,
    AddExpr,
    OppExpr,
    SubExpr,
    MulExpr,
    DivExpr,
    PowExpr,
    SinExpr,
    CosExpr,
    LogExpr,
    ExpExpr,
    SqrtExpr,
)
from arithmetic_lexer import tokens, lexer
from ply import yacc
import math


precedence = (
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
    ('right', 'POW'),
)

def p_statement_expression(p):
    'statement : expression'
    p[0] = p[1]

# I added the statement rule to allow for assignment statements, e.g. x = 2 + 3 will be parsed as an AssignExpr with name x and value AddExpr(Litteral(2), Litteral(3))
def p_statement_assign(p):
    'statement : IDENT EQUALS expression'
    p[0] = AssignExpr(p[1], p[3])


def p_expression_term(p):
    'expression : term'
    p[0] = p[1]

def p_expression_plus(p):
    'expression : expression PLUS term'
    p[0] = AddExpr(p[1], p[3])

def p_expression_minus(p):
    'expression : expression MINUS term'
    p[0] = SubExpr(p[1], p[3])

def p_term_factor(p):
    'term : factor'
    p[0] = p[1]

def p_term_times(p):
    'term : term TIMES factor'
    p[0] = MulExpr(p[1], p[3])

# Handle chained implicit multiplication, e.g. x(x)x, 2pi, (a+b)(c+d), 2sin(pi)
def p_term_implicit_times(p):
    'term : term factor'
    p[0] = MulExpr(p[1], p[2])

def p_term_div(p):
    'term : term DIVIDE factor'
    p[0] = DivExpr(p[1], p[3])


def p_factor_pow(p):
    'factor : atom POW factor'
    p[0] = PowExpr(p[1], p[3])

def p_litteral(p) :
    'atom : NUMBER'
    p[0] = Litteral(p[1])


def p_atom_pi(p):
    'atom : PI'
    p[0] = Litteral(math.pi)


def p_factor_ident(p):
    'atom : IDENT'
    p[0] = VarExpr(p[1])


def p_factor_atom(p):
    'factor : atom'
    p[0] = p[1]

def p_expression_group(p):
    'atom : LPAREN expression RPAREN'
    p[0] = p[2]


def p_atom_sin(p):
    'atom : SIN LPAREN expression RPAREN'
    p[0] = SinExpr(p[3])


def p_atom_cos(p):
    'atom : COS LPAREN expression RPAREN'
    p[0] = CosExpr(p[3])


def p_atom_log(p):
    'atom : LOG LPAREN expression RPAREN'
    p[0] = LogExpr(p[3])


def p_atom_exp(p):
    'atom : EXP LPAREN expression RPAREN'
    p[0] = ExpExpr(p[3])


def p_atom_sqrt(p):
    'atom : SQRT LPAREN expression RPAREN'
    p[0] = SqrtExpr(p[3])

# Handle - e.g. -2 will be parsed as OppExpr(Litteral(2))
def p_expression_opp(p):
    'expression : MINUS expression'
    p[0] = OppExpr(p[2])

# 3 + -(--4*2) I decided not to implement the n + -m case because it can be easily rewritten as n + -(m) and would be better understood by users.

# from documentation https://ply.readthedocs.io/en/latest/ply.html#:~:text=error%20was%20ok%3A-,def%420p_error(p)%3A,-if%20p%3A
def p_error(p):
    
    print("/!\\ Syntax error at '%s'" % p.value if p else "Syntax error at EOF")
    if p and p.value in ('+', '-', '*', '/', '^'):
        print("Did you forget to include an operand before or after the operator '%s'?" % p.value)
    if p and p.value in ('(', ')'):
        print("Did you forget to include a matching parenthesis for '%s'?" % p.value)
    if p and p.value == '=':
        print("Some variable names are reserved for functions (sin, cos, log, exp, sqrt) and cannot be assigned to. Did you forget to include a variable name before the '=' operator?")
    print("========================")


parser = yacc.yacc()



if __name__ == "__main__":
    env = {}

    print("Enter expressions:")
    while True:
        try:
            n = input("")
            if not n: continue
            res = parser.parse(n, lexer=lexer)
            if res:
                print(res.eval(env))
        except EOFError:
            break
        except Exception as e:
            print(f"Error: {e}")