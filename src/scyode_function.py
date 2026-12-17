from scyode_callable import ScyodeCallable
from environment import Environment
from Return import Return
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from interpreter import Interpreter
    from Stmt import Stmt


class ScyodeFunction(ScyodeCallable):

    def __init__(self, declaration: Stmt.Function, closure: Environment):
        self.declaration = declaration
        self.closure = closure

    def arity(self):
        return len(self.declaration.params)

    def call(self, interpreter: Interpreter, arguments: list[object]):
        environment = Environment(self.closure)
        for i in range(len(self.declaration.params)):
            environment.define(self.declaration.params[i].lexeme, arguments[i])

        try:
            interpreter.execute_block(self.declaration.body, environment)
        except Return as return_value:
            return return_value.value

        return None

    def __str__(self):
        return f"<fn {self.declaration.name.lexeme}>"