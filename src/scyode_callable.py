from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from interpreter import Interpreter


class ScyodeCallable(ABC):
    @abstractmethod
    def arity(self): pass
    @abstractmethod
    def call(self, interpreter: Interpreter, arguments: list[object]): pass