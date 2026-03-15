from ply import lex

reserved = {
    'sin': 'SIN',
    'cos': 'COS',
    'log': 'LOG',
    'exp': 'EXP',
    'sqrt': 'SQRT',
    'pi': 'PI',
}

tokens = ('NUMBER',
          'IDENT',
          'PLUS',
          'MINUS',
          'TIMES',
          'DIVIDE',
          'POW',
          'EQUALS',
          'LPAREN',
          'RPAREN',) + tuple(reserved.values())

t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIVIDE  = r'/'
t_POW     = r'\^'
t_EQUALS  = r'='
t_LPAREN  = r'\('
t_RPAREN  = r'\)'
t_ignore = ' '


def t_NUMBER(t):
    r'[0-9]+(\.[0-9]+)?'
    # Keep integers as int and decimals as float.
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t


def t_IDENT(t):
    r'[a-z][a-zA-Z0-9]*'
    # Reserve function names so they are not parsed as variables.
    t.type = reserved.get(t.value, 'IDENT')
    return t

# Error handling rule from https://github.com/dabeaz/ply/blob/master/doc/ply.md
def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    if t.value[0] == ',': # I decided to implement floating number with '.'
        print("Did you mean to use '.' instead of ',' for decimal numbers?")
    t.lexer.skip(1)

lexer = lex.lex()

if __name__ == "__main__" :
    lexer.input('420 242 1337 9000')
    lexer.input('3 + 5 * (10 - 4) / 2')
    lexer.input('((2 + 7)*(4 - 2))')
    for tok in lexer :
        print(tok)