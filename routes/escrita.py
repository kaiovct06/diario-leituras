from flask import Blueprint, jsonify, request

from middlewares.comuns import validarId
from middlewares.livro import validarLeitura, validarLivro
from utils import ler_json, proximo_id, salvar_json

escrita_bp = Blueprint("escrita", __name__)


def montar_livro(id, dados):
    return {
        "id": id,
        "nome": dados["nome"].strip(),
        "preco": dados["preco"],
        "autor": dados["autor"].strip(),
        "status": dados["status"],
        "nota": dados.get("nota"),
        "dataLeitura": dados.get("dataLeitura"),
    }


@escrita_bp.post("/livros")
@validarLivro
@validarLeitura
def cadastrar_livro():
    livros = ler_json("livros.json")
    novo = montar_livro(proximo_id(livros), request.get_json())
    livros.append(novo)
    salvar_json("livros.json", livros)
    return jsonify(novo), 201


@escrita_bp.put("/livros/<id>")
@validarId
@validarLivro
@validarLeitura
def editar_livro(id):
    livros = ler_json("livros.json")
    for posicao, livro in enumerate(livros):
        if livro["id"] == id:
            livros[posicao] = montar_livro(id, request.get_json())
            salvar_json("livros.json", livros)
            return jsonify(livros[posicao]), 200
    return jsonify({"erro": "Livro nao encontrado"}), 404
