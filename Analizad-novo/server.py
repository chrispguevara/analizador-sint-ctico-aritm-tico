from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from parser import Parser
from semantic import Evaluator
from ast_nodes import print_tree
from lexer import Lexer


class MyHandler(BaseHTTPRequestHandler):

    def render_page(self, content=""):
        return f"""
        <html>
        <head>
        <title>Analizador LL(1)</title>
        <style>
            body {{
                font-family: Arial;
                margin: 40px;
                background-color: #f2f2f2;
            }}
            h2 {{
                color: #333;
            }}
            .container {{
                background: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
            }}
            .box {{
                background: #f9f9f9;
                padding: 15px;
                margin-top: 15px;
                border-left: 5px solid #007acc;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
            }}
            th, td {{
                border: 1px solid #ddd;
                padding: 8px;
                text-align: center;
            }}
            th {{
                background-color: #007acc;
                color: white;
            }}
            input[type=text] {{
                width: 400px;
                padding: 5px;
            }}
            input[type=submit] {{
                padding: 5px 15px;
                background-color: #007acc;
                color: white;
                border: none;
                cursor: pointer;
            }}
        </style>
        </head>
        <body>
        <div class="container">
        <h2>Analizador Sintáctico Aritmético</h2>
        <form method="POST">
            <input type="text" name="expr" placeholder="Ingrese expresión..."/>
            <input type="submit" value="Analizar"/>
        </form>
        {content}
        </div>
        </body>
        </html>
        """

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(self.render_page().encode())

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = parse_qs(post_data.decode())

        expr = data.get("expr", [""])[0]

        try:
            # ===== ANÁLISIS LÉXICO =====
            lexer = Lexer(expr)
            tokens = lexer.get_tokens()

            token_rows = ""
            for t in tokens:
                token_rows += f"<tr><td>{t.type}</td><td>{t.value}</td></tr>"

            # ===== ANÁLISIS SINTÁCTICO =====
            parser = Parser(expr)
            tree = parser.parse()
            tree_str = print_tree(tree)

            # ===== EVALUACIÓN =====
            result = Evaluator().visit(tree)

            content = f"""
            <div class="box">
                <h3>Expresión Analizada</h3>
                {expr}
            </div>

            <div class="box">
                <h3>1️. Análisis Léxico (Tokens)</h3>
                <table>
                    <tr><th>Tipo</th><th>Valor</th></tr>
                    {token_rows}
                </table>
            </div>

            <div class="box">
                <h3>2️. Árbol Sintáctico (AST)</h3>
                <pre>{tree_str}</pre>
            </div>

            <div class="box">
                <h3>3️. Evaluación Semántica</h3>
                Resultado Final: <strong>{result}</strong>
            </div>
            """

        except Exception as e:
            content = f"""
            <div class="box">
                <h3>Error Detectado</h3>
                {str(e)}
            </div>
            """

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")

        self.end_headers()
        self.wfile.write(self.render_page(content).encode())


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), MyHandler)
    print("Servidor en http://localhost:8000")
    server.serve_forever()
