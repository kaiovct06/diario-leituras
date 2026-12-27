from flask import Blueprint, jsonify, request

from middlewares.usuario import validarLogin, validarUsuario
from utils import ler_json, proximo_id, salvar_json

usuarios_bp = Blueprint("usuarios", __name__)


@usuarios_bp.post("/usuarios")
@validarUsuario
def cadastrar_usuario():
    dados = request.get_json()
    usuarios = ler_json("usuarios.json")
    email = dados["email"].strip().lower()

    for usuario in usuarios:
        if usuario["email"].lower() == email:
            return jsonify({"erro": "Email ja cadastrado"}), 409

    novo = {
        "id": proximo_id(usuarios),
        "nome": dados["nome"].strip(),
        "email": email,
        "senha": dados["senha"],
    }
    usuarios.append(novo)
    salvar_json("usuarios.json", usuarios)

    # a resposta nunca mostra a senha
    return jsonify({"id": novo["id"], "nome": novo["nome"], "email": novo["email"]}), 201


@usuarios_bp.post("/login")
@validarLogin
def login():
    dados = request.get_json()
    email = dados["email"].strip().lower()

    for usuario in ler_json("usuarios.json"):
        if usuario["email"].lower() == email and usuario["senha"] == dados["senha"]:
            return jsonify({"id": usuario["id"], "nome": usuario["nome"], "email": usuario["email"]}), 200

    return jsonify({"erro": "Email ou senha incorretos"}), 401
