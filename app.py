from datetime import datetime
from flask import Flask, request
from flask_cors import CORS

from routes.leitura import leitura_bp
from routes.escrita import escrita_bp
from routes.exclusao import exclusao_bp
from routes.usuarios import usuarios_bp

NOME_PROJETO = "Diario de Leituras"  # troquem pelo nome do grupo

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False
CORS(app)


@app.before_request
def log_global():
    hora = datetime.now().strftime("%H:%M:%S")
    print(f"[{NOME_PROJETO}] {hora} {request.method} {request.path}")


for bp in (leitura_bp, escrita_bp, exclusao_bp, usuarios_bp):
    app.register_blueprint(bp)

if __name__ == "__main__":
    app.run(port=3000, debug=True)
