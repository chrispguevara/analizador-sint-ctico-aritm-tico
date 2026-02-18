# semantic.py

from visitor import NodeVisitor
from ast_nodes import NumNode, BinOpNode, UnaryOpNode
from errors import SemanticError


class Evaluator(NodeVisitor):

    def visit_NumNode(self, node):
        return node.value

    def visit_UnaryOpNode(self, node):
        return -self.visit(node.node)

    def visit_BinOpNode(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)

        if node.op.type == "PLUS":
            return left + right

        elif node.op.type == "MINUS":
            return left - right

        elif node.op.type == "MUL":
            return left * right

        elif node.op.type == "DIV":
            if right == 0:
                raise SemanticError("División por cero")
            return left / right

        elif node.op.type == "POW":
            return left ** right
