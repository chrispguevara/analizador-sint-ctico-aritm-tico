# ast_nodes.py

class ASTNode:
    pass


class NumNode(ASTNode):
    def __init__(self, value):
        self.value = value


class BinOpNode(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class UnaryOpNode(ASTNode):
    def __init__(self, op, node):
        self.op = op
        self.node = node



def print_tree(node, level=0):
    indent = "  " * level

    if hasattr(node, 'value'):
        return indent + f"Num({node.value})\n"

    if hasattr(node, 'op') and hasattr(node, 'left'):
        result = indent + f"BinOp({node.op.value})\n"
        result += print_tree(node.left, level + 1)
        result += print_tree(node.right, level + 1)
        return result

    if hasattr(node, 'op') and hasattr(node, 'node'):
        result = indent + f"Unary({node.op.value})\n"
        result += print_tree(node.node, level + 1)
        return result
