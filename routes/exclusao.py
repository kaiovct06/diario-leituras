from flask import Blueprint, jsonify

from middlewares.comuns import validarId, verificarArquivo
from utils import ler_json, salvar_json

exclusao_bp = Blueprint("exclusao", __name__)


@exclusao_bp.route("/livros/<id>", methods=["DELETE"])
@validarId
@verificarArquivo("livros.json")
def excluir_livro(id):
    livros = ler_json("livros.json")
    restantes = [livro for livro in livros if livro["id"] != id]

    if len(restantes) == len(livros):
        return jsonify({"erro": "Livro nao encontrado"}), 404

    salvar_json("livros.json", restantes)
    return "", 204
