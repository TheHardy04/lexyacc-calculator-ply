from abc import ABC, abstractmethod
import math
from numbers import Number

# AST (Abstract Syntax Tree) for arithmetic expressions. This is the internal representation of the expressions that we will manipulate in our calculator.

class AExpr(ABC):
    """ This class is abstract and serves as a superclass for all Arithmetic Expressions
    """

    @abstractmethod
    def eval(self, env: dict[str, Number] | None = None) -> Number:
        pass

    @abstractmethod
    def __str__(self)-> str:
        pass

    def to_ast(self) -> str:
        """Return a compact, readable prefix representation of the AST."""
        return self.__class__.__name__

    def simplify(self) -> "AExpr":
        """Return a simplified expression (constant folding + algebraic identities)."""
        return self



class Litteral(AExpr):
    """ This class represents the constant expressions. It inherits from AExpr and, unlike AExpr,
        it is a concrete class (because 'eval' is implemented).
    """
    def __init__(self, v: Number = 0) -> None:
        super().__init__()
        self._value = v

    def eval(self, env: dict[str, Number] | None = None) -> Number:
        return self._value
    
    def __str__(self) -> str:
        return f"{self._value}"

    def to_ast(self) -> str:
        return f"Lit({self._value})"


class BExpr(AExpr):
    """ This class represents the binary expressions and, by inheritance, it is abstract.
        The reason is that the 'eval' abstract method is not yet implemented.
        This class has four concrete subclasses that represent 
        addition, subtraction, multiplication and division expressions.
    """

    def __init__(self, l: AExpr = None, r: AExpr = None) -> None:
        super().__init__()
        self._left = l
        self._right = r


def _is_lit(expr: AExpr, value: Number | None = None) -> bool:
    if not isinstance(expr, Litteral):
        return False
    if value is None:
        return True
    return expr._value == value
    



class AddExpr(BExpr):
    """ Now come the concrete instances of binary expressions
    """

    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) + self._right.eval(env)
    
    def __str__(self) -> str:
        return f"({self._left.__str__()} + {self._right.__str__()})"

    def to_ast(self) -> str:
        return f"Add({self._left.to_ast()},{self._right.to_ast()})"

    def simplify(self) -> AExpr:
        left = self._left.simplify()
        right = self._right.simplify()
        if _is_lit(left, 0):
            return right
        if _is_lit(right, 0):
            return left
        if _is_lit(left) and _is_lit(right):
            return Litteral(left._value + right._value)
        return AddExpr(left, right)


class SubExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) - self._right.eval(env)
    
    def __str__(self) -> str:
        return f"({self._left.__str__()} - {self._right.__str__()})"

    def to_ast(self) -> str:
        return f"Sub({self._left.to_ast()},{self._right.to_ast()})"

    def simplify(self) -> AExpr:
        left = self._left.simplify()
        right = self._right.simplify()
        if _is_lit(right, 0):
            return left
        if _is_lit(left) and _is_lit(right):
            return Litteral(left._value - right._value)
        return SubExpr(left, right)


class MulExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) * self._right.eval(env)

    def __str__(self) -> str:
        return f"({self._left.__str__()} * {self._right.__str__()})"

    def to_ast(self) -> str:
        return f"Mul({self._left.to_ast()},{self._right.to_ast()})"

    def simplify(self) -> AExpr:
        left = self._left.simplify()
        right = self._right.simplify()
        if _is_lit(left, 0) or _is_lit(right, 0):
            return Litteral(0)
        if _is_lit(left, 1):
            return right
        if _is_lit(right, 1):
            return left
        if _is_lit(left) and _is_lit(right):
            return Litteral(left._value * right._value)
        return MulExpr(left, right)


class DivExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) / self._right.eval(env)
    
    def __str__(self) -> str:
        return f"({self._left.__str__()} / {self._right.__str__()})"

    def to_ast(self) -> str:
        return f"Div({self._left.to_ast()},{self._right.to_ast()})"

    def simplify(self) -> AExpr:
        left = self._left.simplify()
        right = self._right.simplify()
        if _is_lit(left, 0):
            return Litteral(0)
        if _is_lit(right, 1):
            return left
        if _is_lit(left) and _is_lit(right):
            return Litteral(left._value / right._value)
        return DivExpr(left, right)


class PowExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) ** self._right.eval(env)

    def __str__(self) -> str:
        return f"({self._left.__str__()} ^ {self._right.__str__()})"

    def to_ast(self) -> str:
        return f"Pow({self._left.to_ast()},{self._right.to_ast()})"

    def simplify(self) -> AExpr:
        left = self._left.simplify()
        right = self._right.simplify()
        if _is_lit(right, 0):
            return Litteral(1)
        if _is_lit(right, 1):
            return left
        if _is_lit(left, 0):
            return Litteral(0)
        if _is_lit(left, 1):
            return Litteral(1)
        if _is_lit(left) and _is_lit(right):
            return Litteral(left._value ** right._value)
        return PowExpr(left, right)
    
class UnaryExpr(AExpr):
    def __init__(self, val:AExpr = None) -> None:
        super().__init__()
        self._val = val


class OppExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return -self._val.eval(env)
    
    def __str__(self) -> str:
        return f"-{self._val.__str__()}"

    def to_ast(self) -> str:
        return f"Neg({self._val.to_ast()})"

    def simplify(self) -> AExpr:
        val = self._val.simplify()
        if _is_lit(val):
            return Litteral(-val._value)
        return OppExpr(val)

## other math functions: sin, cos, log, exp, sqrt because why not? 

class SinExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.sin(self._val.eval(env))

    def __str__(self) -> str:
        return f"sin({self._val.__str__()})"

    def to_ast(self) -> str:
        return f"Sin({self._val.to_ast()})"

    def simplify(self) -> AExpr:
        val = self._val.simplify()
        if _is_lit(val):
            return Litteral(math.sin(val._value))
        return SinExpr(val)


class CosExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.cos(self._val.eval(env))

    def __str__(self) -> str:
        return f"cos({self._val.__str__()})"

    def to_ast(self) -> str:
        return f"Cos({self._val.to_ast()})"

    def simplify(self) -> AExpr:
        val = self._val.simplify()
        if _is_lit(val):
            return Litteral(math.cos(val._value))
        return CosExpr(val)


class LogExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.log(self._val.eval(env))

    def __str__(self) -> str:
        return f"log({self._val.__str__()})"

    def to_ast(self) -> str:
        return f"Log({self._val.to_ast()})"

    def simplify(self) -> AExpr:
        val = self._val.simplify()
        if _is_lit(val):
            return Litteral(math.log(val._value))
        return LogExpr(val)


class ExpExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.exp(self._val.eval(env))

    def __str__(self) -> str:
        return f"exp({self._val.__str__()})"

    def to_ast(self) -> str:
        return f"Exp({self._val.to_ast()})"

    def simplify(self) -> AExpr:
        val = self._val.simplify()
        if _is_lit(val):
            return Litteral(math.exp(val._value))
        return ExpExpr(val)


class SqrtExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.sqrt(self._val.eval(env))

    def __str__(self) -> str:
        return f"sqrt({self._val.__str__()})"

    def to_ast(self) -> str:
        return f"Sqrt({self._val.to_ast()})"

    def simplify(self) -> AExpr:
        val = self._val.simplify()
        if _is_lit(val):
            return Litteral(math.sqrt(val._value))
        return SqrtExpr(val)


# I added the VarExpr and AssignExpr classes to allow for variables and assignment statements.
class VarExpr(AExpr):
    def __init__(self, name: str) -> None:
        super().__init__()
        self._name = name

    def eval(self, env: dict[str, Number] | None = None) -> Number:
        if env is None:
            env = {}
        if self._name not in env:
            raise NameError(f"Undefined variable: {self._name}")
        return env[self._name]

    def __str__(self) -> str:
        return self._name

    def to_ast(self) -> str:
        return f"Var({self._name})"


class AssignExpr(AExpr):
    def __init__(self, name: str, value_expr: AExpr) -> None:
        super().__init__()
        self._name = name
        self._value_expr = value_expr

    def eval(self, env: dict[str, Number] | None = None) -> Number:
        if env is None:
            env = {}
        value = self._value_expr.eval(env)
        env[self._name] = value
        return value

    def __str__(self) -> str:
        return f"{self._name} = {self._value_expr.__str__()}"

    def to_ast(self) -> str:
        return f"Assign({self._name},{self._value_expr.to_ast()})"

    def simplify(self) -> AExpr:
        return AssignExpr(self._name, self._value_expr.simplify())


## TODO 0: define the object representing the expression (2 + (2 + 2))
##         then, define the object representing the expression ((2 + 2) + 2)

## TODO 1: implement the eval methods of the SubExpr, MulExpr and DivExpr classes

## TODO 2: perform the test at line 81, and check that it passes. Add a few more tests.

## TODO 3: add an abstract class for unary expressions,
## and one concrete subclass for "Opposites" -1 will be represented as "OppExpr(Litteral(1))"

## TODO 4: add an abstract __str__ method to AExpr and implement it 
## for all concrete classes (add parentheses everywhere when it is necessary)

## TODO (Not now. Later) : add variables. What do you need to change?

if __name__ == "__main__":
    onePlusTwo = AddExpr(Litteral(1), Litteral(2))
    print(f"Hello, World {onePlusTwo.eval()}")
    todo0_left_assoc = AddExpr(AddExpr(Litteral(2), Litteral(2)), Litteral(2))
    todo0_right_assoc = AddExpr(Litteral(2), AddExpr(Litteral(2), Litteral(2)))
    print(f"todo0_left_assoc: {todo0_left_assoc.eval()}")
    print(f"todo0_right_assoc: {todo0_right_assoc.eval()}")

    # TODO 2 - a few additional checks
    assert SubExpr(Litteral(5), Litteral(3)).eval() == 2
    assert MulExpr(Litteral(4), Litteral(3)).eval() == 12
    assert DivExpr(Litteral(8), Litteral(2)).eval() == 4

    e = MulExpr(AddExpr(Litteral(1),Litteral(2)),DivExpr(Litteral(2),Litteral(2)))
    print(f"value should be 3 : {e.eval()}")
    todo3 = OppExpr(Litteral(1))
    print(f"todo3: {todo3.eval()}")
    todo4 = OppExpr(DivExpr(AddExpr(Litteral(1), Litteral(2)), Litteral(2)))
    print(f"todo4.eval(): {todo4.eval()}")
    print(f"todo4.__str__(): {todo4.__str__()}")