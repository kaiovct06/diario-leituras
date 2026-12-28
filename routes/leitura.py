from flask import Blueprint, jsonify

from middlewares.comuns import validarId, verificarArquivo
from utils import ler_json

leitura_bp = Blueprint("leitura", __name__)


@leitura_bp.get("/livros")
@verificarArquivo("livros.json")
def listar_livros():
    livros = ler_json("livros.json")
    # lidos mais recentemente primeiro; sem data de leitura vao para o final
    ordenados = sorted(livros, key=lambda livro: livro["dataLeitura"] or "", reverse=True)
    return jsonify(ordenados), 200


@leitura_bp.get("/livros/<id>")
@validarId
def buscar_livro(id):
    for livro in ler_json("livros.json"):
        if livro["id"] == id:
            return jsonify(livro), 200
    return jsonify({"erro": "Livro nao encontrado"}), 404