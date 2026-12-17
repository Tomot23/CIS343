from scyode_callable import ScyodeCallable
import time
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from interpreter import Interpreter


class Clock(ScyodeCallable):

    def arity(self):
        return 0
    
    def call(self, interpreter: Interpreter, arguments: list[object]):
        return time.time()
    
    def __str__(self):
        return "<native fn>"

class IsInt(ScyodeCallable):

    def arity(self):
        return 1

    def call(self, interpreter: Interpreter, arguments: list[int]):
        n = arguments[0]
        return isinstance(n, float) and n % 1 == 0

    def __str__(self):
        return "<native fn>"

fns = {"clock" : Clock(),
       "is_int" : IsInt()}