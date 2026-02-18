from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from parser import Parser
from semantic import Evaluator
from ast_nodes import print_tree
from lexer import Lexer


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        html = """
        <html>
        <head>
        <title>Analizador LL(1)</title>
        <style>
        body { font-family: Arial; margin: 40px; }
        textarea { width: 600px; height: 120px; }
        .box { background: #f4f4f4; padding: 15px; margin-top: 15px; }
        </style>
        </head>
        <body>
        <h2>Analizador Sintáctico LL(1)</h2>
        <form method="POST">
            <input type="text" name="expr" size="50"/>
            <input type="submit" value="Analizar"/>
        </form>
        </body>
        </html>
        """

        self.wfile.write(html.encode())

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = parse_qs(post_data.decode())

        expr = data.get("expr", [""])[0]

        try:
            # ANÁLISIS LÉXICO
            lexer = Lexer(expr)
            tokens = lexer.get_tokens()

            token_str = "<br>".join(str(t) for t in tokens)

            # ANÁLISIS SINTÁCTICO
            parser = Parser(expr)
            tree = parser.parse()

            tree_str = print_tree(tree)

            # EVALUACIÓN
            result = Evaluator().visit(tree)

            response = f"""
            <html>
            <body>
            <h2>Resultado del Análisis</h2>

            <div class="box">
            <h3>1️⃣ Tokens (Análisis Léxico)</h3>
            {token_str}
            </div>

            <div class="box">
            <h3>2️⃣ Árbol Sintáctico (AST)</h3>
            <pre>{tree_str}</pre>
            </div>

            <div class="box">
            <h3>3️⃣ Evaluación Semántica</h3>
            Resultado: {result}
            </div>

            <br>
            <a href="/">Nueva expresión</a>

            </body>
            </html>
            """

        except Exception as e:
            response = f"""
            <html>
            <body>
            <h2>Error detectado</h2>
            <div class="box">
            {str(e)}
            </div>
            <br>
            <a href="/">Intentar nuevamente</a>
            </body>
            </html>
            """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(response.encode())


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), MyHandler)
    print("Servidor en http://localhost:8000")
    server.serve_forever()
