from scyode_token import Token
from abc import ABC, abstractmethod


class Expr:
	class Visitor(ABC):
		@abstractmethod
		def visit_assign_expr(self, expr: Expr.Assign): pass
		@abstractmethod
		def visit_binary_expr(self, expr: Expr.Binary): pass
		@abstractmethod
		def visit_call_expr(self, expr: Expr.Call): pass
		@abstractmethod
		def visit_grouping_expr(self, expr: Expr.Grouping): pass
		@abstractmethod
		def visit_literal_expr(self, expr: Expr.Literal): pass
		@abstractmethod
		def visit_logical_expr(self, expr: Expr.Logical): pass
		@abstractmethod
		def visit_unary_expr(self, expr: Expr.Unary): pass
		@abstractmethod
		def visit_variable_expr(self, expr: Expr.Variable): pass

	@abstractmethod
	def accept(vistor: Visitor): pass

	class Assign:
		def __init__(self, name: Token, value: Expr):
			self.name = name
			self.value = value

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_assign_expr(self)

	class Binary:
		def __init__(self, left: Expr, operator: Token, right: Expr):
			self.left = left
			self.operator = operator
			self.right = right

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_binary_expr(self)

	class Call:
		def __init__(self, callee: Expr, paren: Token, arguments: list[Expr]):
			self.callee = callee
			self.paren = paren
			self.arguments = arguments

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_call_expr(self)

	class Grouping:
		def __init__(self, expression: Expr):
			self.expression = expression

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_grouping_expr(self)

	class Literal:
		def __init__(self, value: object):
			self.value = value

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_literal_expr(self)

	class Logical:
		def __init__(self, left: Expr, operator: Token, right: Expr):
			self.left = left
			self.operator = operator
			self.right = right

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_logical_expr(self)

	class Unary:
		def __init__(self, operator: Token, right: Expr):
			self.operator = operator
			self.right = right

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_unary_expr(self)

	class Variable:
		def __init__(self, name: Token):
			self.name = name

		def accept(self, visitor: Expr.Visitor):
			return visitor.visit_variable_expr(self)

