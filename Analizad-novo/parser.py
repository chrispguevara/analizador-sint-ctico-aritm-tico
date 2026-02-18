# parser.py

from lexer import Lexer
from ast_nodes import NumNode, BinOpNode, UnaryOpNode
from errors import SyntaxError


class Parser:
    def __init__(self, text):
        self.lexer = Lexer(text)
        self.tokens = self.lexer.get_tokens()
        self.pos = 0
        self.current_token = self.tokens[self.pos]

    def error(self, message="Error sintáctico"):
        raise SyntaxError(message)

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.pos += 1
            self.current_token = self.tokens[self.pos]
        else:
            self.error(f"Se esperaba {token_type} y se encontró {self.current_token.type}")

    # F → NUMBER | (E) | -F
    def factor(self):
        token = self.current_token

        if token.type == "MINUS":
            self.eat("MINUS")
            return UnaryOpNode(token, self.factor())

        elif token.type == "NUMBER":
            self.eat("NUMBER")
            return NumNode(token.value)

        elif token.type == "LPAREN":
            self.eat("LPAREN")
            node = self.expr()
            self.eat("RPAREN")
            return node

        else:
            self.error("Factor inválido")

    # P → F (^ P)?
    def power(self):
        node = self.factor()

        if self.current_token.type == "POW":
            token = self.current_token
            self.eat("POW")
            node = BinOpNode(node, token, self.power())

        return node

    # T → P ((*|/) P)*
    def term(self):
        node = self.power()

        while self.current_token.type in ("MUL", "DIV"):
            token = self.current_token
            if token.type == "MUL":
                self.eat("MUL")
            elif token.type == "DIV":
                self.eat("DIV")

            node = BinOpNode(node, token, self.power())

        return node

    # E → T ((+|-) T)*
    def expr(self):
        node = self.term()

        while self.current_token.type in ("PLUS", "MINUS"):
            token = self.current_token
            if token.type == "PLUS":
                self.eat("PLUS")
            elif token.type == "MINUS":
                self.eat("MINUS")

            node = BinOpNode(node, token, self.term())

        return node

    def parse(self):
        node = self.expr()

        if self.current_token.type != "EOF":
            self.error("Expresión inválida")

        return node
