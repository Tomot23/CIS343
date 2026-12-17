from Expr import Expr, Token
from abc import ABC, abstractmethod


class Stmt:
	class Visitor(ABC):
		@abstractmethod
		def visit_block_stmt(self, stmt: Stmt.Block): pass
		@abstractmethod
		def visit_expression_stmt(self, stmt: Stmt.Expression): pass
		@abstractmethod
		def visit_function_stmt(self, stmt: Stmt.Function): pass
		@abstractmethod
		def visit_if_stmt(self, stmt: Stmt.If): pass
		@abstractmethod
		def visit_print_stmt(self, stmt: Stmt.Print): pass
		@abstractmethod
		def visit_return_stmt(self, stmt: Stmt.Return): pass
		@abstractmethod
		def visit_var_stmt(self, stmt: Stmt.Var): pass
		@abstractmethod
		def visit_while_stmt(self, stmt: Stmt.While): pass

	@abstractmethod
	def accept(vistor: Visitor): pass

	class Block:
		def __init__(self, statements: list[Stmt]):
			self.statements = statements

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_block_stmt(self)

	class Expression:
		def __init__(self, expression: Expr):
			self.expression = expression

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_expression_stmt(self)

	class Function:
		def __init__(self, name: Token, params: list[Token], body: list[Stmt]):
			self.name = name
			self.params = params
			self.body = body

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_function_stmt(self)

	class If:
		def __init__(self, condition: Expr, then_branch: Stmt, else_branch: Stmt):
			self.condition = condition
			self.then_branch = then_branch
			self.else_branch = else_branch

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_if_stmt(self)

	class Print:
		def __init__(self, expression: Expr):
			self.expression = expression

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_print_stmt(self)

	class Return:
		def __init__(self, keyword: Token, value: Expr):
			self.keyword = keyword
			self.value = value

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_return_stmt(self)

	class Var:
		def __init__(self, name: Token, initializer: Expr):
			self.name = name
			self.initializer = initializer

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_var_stmt(self)

	class While:
		def __init__(self, condition: Expr, body: Stmt):
			self.condition = condition
			self.body = body

		def accept(self, visitor: Stmt.Visitor):
			return visitor.visit_while_stmt(self)

