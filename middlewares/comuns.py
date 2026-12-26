import os
from functools import wraps
from flask import jsonify
from utils import caminho


def verificarArquivo(arquivo):
    def decorador(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if not os.path.exists(caminho(arquivo)):
                return jsonify({"erro": "Arquivo de dados nao encontrado"}), 500
            return f(*args, **kwargs)
        return wrapper
    return decorador


def validarId(f):
    @wraps(f)
    def wrapper(id, *args, **kwargs):
        if not id.isdecimal():
            return jsonify({"erro": "ID deve ser numerico"}), 400
        return f(int(id), *args, **kwargs)
    return wrapper
