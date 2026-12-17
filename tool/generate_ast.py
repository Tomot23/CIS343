import sys


class GenerateAst():

    def main():
        if len(sys.argv) != 2:
            print("Usage: python generate_ast.py <output directory>")
            sys.exit(64)
        output_dir = sys.argv[1]

        GenerateAst.define_ast(output_dir, "Expr", [
            "Assign     = name: Token, value: Expr",
            "Binary     = left: Expr, operator: Token, right: Expr",
            "Call       = callee: Expr, paren: Token, arguments: list[Expr]",
            "Grouping   = expression: Expr",
            "Literal    = value: object",
            "Logical    = left: Expr, operator: Token, right: Expr",
            "Unary      = operator: Token, right: Expr",
            "Variable   = name: Token"
        ])

        GenerateAst.define_ast(output_dir, "Stmt", [
            "Block      = statements: list[Stmt]",
            "Expression = expression: Expr",
            "Function   = name: Token, params: list[Token], body: list[Stmt]",
            "If         = condition: Expr, " \
                        "then_branch: Stmt, else_branch: Stmt",
            "Print      = expression: Expr",
            "Return     = keyword: Token, value: Expr",
            "Var        = name: Token, initializer: Expr",
            "While      = condition: Expr, body: Stmt"
        ])
        
    def define_ast(output_dir: str, base_name:str, types: list[str]):
        path = output_dir + base_name + ".py"
        with open(path, "w") as f:
            if base_name == "Expr":
                f.write("from scyode_token import Token\n")
            elif base_name == "Stmt":
                f.write("from Expr import Expr, Token\n")
            f.write("from abc import ABC, abstractmethod\n\n\n")

            f.write("class " + base_name + ":\n")

            GenerateAst.define_visitor(f, base_name, types)

            f.write("\n\t@abstractmethod\n")
            f.write("\tdef accept(vistor: Visitor): pass\n\n")

            for type in types:
                class_name = type.split('=')[0].strip()
                fields = type.split('=')[1].strip()
                GenerateAst.define_type(f, base_name, class_name, fields)
                f.write("\n")

    def define_type(writer, base_name: str, class_name:str, field_list:str):
        writer.write(f"\tclass {class_name}:\n")

        writer.write(f"\t\tdef __init__(self, {field_list}):\n")

        fields = field_list.split(", ")
        for field in fields:
            name = field.split(": ")[0]
            writer.write(f"\t\t\tself.{name} = {name}\n")

        writer.write(f"\n\t\tdef accept(self, visitor: "\
                     f"{base_name}.Visitor):\n")
        writer.write(f"\t\t\treturn visitor.visit_{class_name.lower()}_" \
                     f"{base_name.lower()}(self)\n")

    def define_visitor(writer, base_name:str, types:list[str]):
        writer.write("\tclass Visitor(ABC):\n")

        for type in types:
            type_name = type.split("=")[0].strip()
            writer.write("\t\t@abstractmethod\n")
            writer.write(f"\t\tdef visit_{type_name.lower()}_" \
                         f"{base_name.lower()}(self, {base_name.lower()}: " \
                         f"{base_name}.{type_name}): pass\n")

if __name__ == "__main__":
    GenerateAst.main()