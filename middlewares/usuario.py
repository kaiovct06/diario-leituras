from functools import wraps

from flask import jsonify, request


def preenchido(valor):
    return isinstance(valor, str) and valor.strip() != ""


def validarUsuario(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        dados = request.get_json(silent=True)
        if not isinstance(dados, dict):
            return jsonify({"erro": "Envie os dados em JSON"}), 400
        for campo in ("nome", "email", "senha"):
            if not preenchido(dados.get(campo)):
                return jsonify({"erro": f"O campo {campo} e obrigatorio"}), 400
        if "@" not in dados["email"]:
            return jsonify({"erro": "O email deve conter @"}), 400
        return f(*args, **kwargs)
    return wrapper


def validarLogin(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        dados = request.get_json(silent=True)
        if not isinstance(dados, dict):
            return jsonify({"erro": "Envie os dados em JSON"}), 400
        for campo in ("email", "senha"):
            if not preenchido(dados.get(campo)):
                return jsonify({"erro": f"O campo {campo} e obrigatorio"}), 400
        return f(*args, **kwargs)
    return wrapper
