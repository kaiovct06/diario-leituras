import re
from datetime import date
from functools import wraps

from flask import jsonify, request


def erro(mensagem):
    return jsonify({"erro": mensagem}), 400


def validarLivro(f):
    """Validacao padrao: nome, autor e preco."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        dados = request.get_json(silent=True)
        if not isinstance(dados, dict):
            return erro("Envie os dados em JSON")
        for campo in ("nome", "autor"):
            valor = dados.get(campo)
            if not isinstance(valor, str) or not valor.strip():
                return erro(f"O campo {campo} e obrigatorio")
        preco = dados.get("preco")
        if type(preco) not in (int, float) or not preco > 0:
            return erro("O preco deve ser um numero maior que 0")
        return f(*args, **kwargs)
    return wrapper


def validarLeitura(f):
    """Regra do tema: status, nota e data de leitura."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        dados = request.get_json()
        status = dados.get("status")
        nota = dados.get("nota")
        data_leitura = dados.get("dataLeitura")

        if status not in ("lido", "quero_ler"):
            return erro("O status deve ser lido ou quero_ler")

        if status == "quero_ler":
            if nota is not None or data_leitura is not None:
                return erro("Livro quero_ler nao pode ter nota nem dataLeitura")
        else:
            formato = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
            if not isinstance(data_leitura, str) or not re.fullmatch(formato, data_leitura):
                return erro("dataLeitura e obrigatoria no formato AAAA-MM-DD")
            try:
                dia = date.fromisoformat(data_leitura)
            except ValueError:
                return erro("dataLeitura nao e uma data valida")
            if dia > date.today():
                return erro("dataLeitura nao pode ser futura")
            if nota is not None and (type(nota) not in (int, float) or not 0 <= nota <= 5):
                return erro("A nota deve ser de 0 a 5")

        return f(*args, **kwargs)
    return wrapper
