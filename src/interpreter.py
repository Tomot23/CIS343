from Expr import Expr
from Stmt import Stmt
from scyode_token import TokenType, Token
from environment import Environment
from runtime_error import RuntimeError
from error_handler import ErrorHandler
from scyode_callable import ScyodeCallable
from native_functions import fns
from scyode_function import ScyodeFunction
from Return import Return


class Interpreter(Expr.Visitor, Stmt.Visitor):

    globals = Environment()
    for name, function in fns.items():
        globals.define(name, function)

    environment = globals

    def interpret(self, statements: list[Stmt]):
        try:
            for statement in statements:
                self.execute(statement)
        except RuntimeError as e:
            ErrorHandler.runtime_error(e)

    def visit_binary_expr(self, expr: Expr.Binary):
        left = self.evaluate(expr.left)
        right = self.evaluate(expr.right)

        match expr.operator.type:
            case TokenType.BANG_EQUAL:
                return not self.is_equal(left, right)
            case TokenType.EQUAL_EQUAL:
                return self.is_equal(left, right)
            case TokenType.GREATER:
                self.check_number_operands(expr.operator, left, right)
                return float(left) > float(right)
            case TokenType.GREATER_EQUAL:
                self.check_number_operands(expr.operator, left, right)
                return float(left) >= float(right)
            case TokenType.LESS:
                self.check_number_operands(expr.operator, left, right)
                return float(left) < float(right)
            case TokenType.LESS_EQUAL:
                self.check_number_operands(expr.operator, left, right)
                return float(left) <= float(right)
            case TokenType.MINUS:
                self.check_number_operands(expr.operator, left, right)
                return float(left) - float(right)
            case TokenType.PLUS:
                if type(left) is float and type(right) is float:
                    return float(left) + float(right)
                if type(left) is str and type(right) is str:
                    return str(left) + str(right)
                raise RuntimeError(expr.operator, "Operands must be two" \
                                   " numbers or two strings")
            case TokenType.SLASH:
                self.check_number_operands(expr.operator, left, right)
                return float(left) / float(right)
            case TokenType.DOUBLE_SLASH:
                self.check_number_operands(expr.operator, left, right)
                return float(left) // float(right)
            case TokenType.PERCENT:
                self.check_number_operands(expr.operator, left, right)
                return float(left) % float(right)
            case TokenType.STAR:
                self.check_number_operands(expr.operator, left, right)
                return float(left) * float(right)

        return None

    def visit_call_expr(self, expr: Expr.Call):
        callee = self.evaluate(expr.callee)

        arguments = []
        for argument in expr.arguments:
            arguments.append(self.evaluate(argument))

        if not isinstance(callee, ScyodeCallable):
            raise RuntimeError(expr.paren, 
                               "Can only call functions and classes")

        if len(arguments) != callee.arity():
            raise RuntimeError(expr.paren, 
            f"Expected {callee.arity()} arugments but got {len(arguments)}")

        return callee.call(self, arguments)


    def visit_grouping_expr(self, expr: Expr.Grouping):
        return self.evaluate(expr.expression)

    def visit_literal_expr(self, expr: Expr.Literal):
        return expr.value

    def visit_logical_expr(self, expr: Expr.Logical):
        left = self.evaluate(expr.left)

        if expr.operator.type == TokenType.OR:
            if self.is_truthy(left): return left
        else:
            if not self.is_truthy(left): return left

        return self.evaluate(expr.right)

    def visit_unary_expr(self, expr: Expr.Unary):
        right = self.evaluate(expr.right)

        match expr.operator.type:
            case TokenType.BANG:
                return not self.is_truthy(right)
            case TokenType.MINUS:
                self.check_number_operand(expr.operator, right)
                return -float(right)

        return None

    def visit_variable_expr(self, expr: Expr.Variable):
        return self.environment.get(expr.name)

    @staticmethod
    def check_number_operand(operator: Token, operand: object):
        if type(operand) is float: return
        raise RuntimeError(operator, "Operand must be a number")

    @staticmethod
    def check_number_operands(operator: Token, left: object, right: object):
        if type(left) is float and type(right) is float: return
        raise RuntimeError(operator, "Operands must be numbers")

    @staticmethod
    def is_truthy(object: object):
        if object == None: return False
        if type(object) is bool: return bool(object)
        return True

    @staticmethod
    def is_equal(a: object, b: object):
        if a == None and b == None: return True
        if a == None: return False
        return a == b

    @staticmethod
    def stringify(object: object):
        if object == None: return "nil"

        if type(object) is float:
            text = str(object)
            if text.endswith(".0"):
                text = text[0:len(text) - 2]
            return text

        return str(object)

    def evaluate(self, expr: Expr):
        return expr.accept(self)

    def execute(self, stmt: Stmt):
        stmt.accept(self)

    def execute_block(self, statments: list[Stmt], environment: Environment):
        previous = self.environment
        try:
            self.environment = environment

            for statement in statments:
                self.execute(statement)
        finally:
            self.environment = previous

    def visit_block_stmt(self, stmt: Stmt.Block):
        self.execute_block(stmt.statements, Environment(self.environment))
        return None

    def visit_expression_stmt(self, stmt: Stmt.Expression):
        self.evaluate(stmt.expression)
        return None

    def visit_function_stmt(self, stmt: Stmt.Function):
        function = ScyodeFunction(stmt, self.environment)
        self.environment.define(stmt.name.lexeme, function)
        return None

    def visit_if_stmt(self, stmt: Stmt.If):
        if self.is_truthy(self.evaluate(stmt.condition)):
            self.execute(stmt.then_branch)
        elif stmt.else_branch is not None:
            self.execute(stmt.else_branch)
        return None

    def visit_print_stmt(self, stmt: Stmt.Print):
        value = self.evaluate(stmt.expression)
        print(self.stringify(value))
        return None

    def visit_return_stmt(self, stmt: Stmt.Return):
        value = None
        if stmt.value is not None: value = self.evaluate(stmt.value)

        raise Return(value)

    def visit_var_stmt(self, stmt: Stmt.Var):
        value = None
        if stmt.initializer is not None:
            value = self.evaluate(stmt.initializer)

        self.environment.define(stmt.name.lexeme, value)
        return None

    def visit_while_stmt(self, stmt: Stmt.While):
        while (self.is_truthy(self.evaluate(stmt.condition))):
            self.execute(stmt.body)
        return None

    def visit_assign_expr(self, expr: Expr.Assign):
        value = self.evaluate(expr.value)
        self.environment.assign(expr.name, value)
        return value