from abc import ABC, abstractmethod
import math
from numbers import Number


class AExpr(ABC):
    """ This class is abstract and serves as a superclass for all Arithmetic Expressions
    """

    @abstractmethod
    def eval(self, env: dict[str, Number] | None = None) -> Number:
        pass

    @abstractmethod
    def __str__(self)-> str:
        pass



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
    



class AddExpr(BExpr):
    """ Now come the concrete instances of binary expressions
    """

    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) + self._right.eval(env)
    
    def __str__(self) -> str:
        return f"({self._left.__str__()} + {self._right.__str__()})"


class SubExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) - self._right.eval(env)
    
    def __str__(self) -> str:
        return f"({self._left.__str__()} - {self._right.__str__()})"


class MulExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) * self._right.eval(env)

    def __str__(self) -> str:
        return f"({self._left.__str__()} * {self._right.__str__()})"


class DivExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) / self._right.eval(env)
    
    def __str__(self) -> str:
        return f"({self._left.__str__()} / {self._right.__str__()})"


class PowExpr(BExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return self._left.eval(env) ** self._right.eval(env)

    def __str__(self) -> str:
        return f"({self._left.__str__()} ^ {self._right.__str__()})"
    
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

## other math functions: sin, cos, log, exp, sqrt because why not? 

class SinExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.sin(self._val.eval(env))

    def __str__(self) -> str:
        return f"sin({self._val.__str__()})"


class CosExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.cos(self._val.eval(env))

    def __str__(self) -> str:
        return f"cos({self._val.__str__()})"


class LogExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.log(self._val.eval(env))

    def __str__(self) -> str:
        return f"log({self._val.__str__()})"


class ExpExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.exp(self._val.eval(env))

    def __str__(self) -> str:
        return f"exp({self._val.__str__()})"


class SqrtExpr(UnaryExpr):
    def eval(self, env: dict[str, Number] | None = None):
        if env is None:
            env = {}
        return math.sqrt(self._val.eval(env))

    def __str__(self) -> str:
        return f"sqrt({self._val.__str__()})"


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