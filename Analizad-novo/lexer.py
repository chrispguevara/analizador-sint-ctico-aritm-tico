# lexer.py

from errors import LexicalError


class Token:
    def __init__(self, type_, value, position=None):
        self.type = type_
        self.value = value
        self.position = position

    def __repr__(self):
        return f"{self.type}:{self.value}"


class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = self.text[self.pos] if self.text else None

    def advance(self):
        self.pos += 1
        if self.pos < len(self.text):
            self.current_char = self.text[self.pos]
        else:
            self.current_char = None

    def skip_whitespace(self):
        while self.current_char and self.current_char.isspace():
            self.advance()

    def number(self):
        result = ''
        dot_count = 0
        start_pos = self.pos

        while self.current_char and (self.current_char.isdigit() or self.current_char == '.'):
            if self.current_char == '.':
                dot_count += 1
                if dot_count > 1:
                    raise LexicalError("Número decimal inválido")
            result += self.current_char
            self.advance()

        return Token("NUMBER", float(result), start_pos)

    def get_tokens(self):
        tokens = []

        while self.current_char:
            if self.current_char.isspace():
                self.skip_whitespace()

            elif self.current_char.isdigit():
                tokens.append(self.number())

            elif self.current_char == '+':
                tokens.append(Token("PLUS", '+', self.pos))
                self.advance()

            elif self.current_char == '-':
                tokens.append(Token("MINUS", '-', self.pos))
                self.advance()

            elif self.current_char == '*':
                tokens.append(Token("MUL", '*', self.pos))
                self.advance()

            elif self.current_char == '/':
                tokens.append(Token("DIV", '/', self.pos))
                self.advance()

            elif self.current_char == '^':
                tokens.append(Token("POW", '^', self.pos))
                self.advance()

            elif self.current_char == '(':
                tokens.append(Token("LPAREN", '(', self.pos))
                self.advance()

            elif self.current_char == ')':
                tokens.append(Token("RPAREN", ')', self.pos))
                self.advance()

            else:
                raise LexicalError(f"Carácter inválido: {self.current_char}")

        tokens.append(Token("EOF", None))
        return tokens
