import json
import os

PASTA_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def caminho(arquivo):
    return os.path.join(PASTA_DATA, arquivo)


def ler_json(arquivo):
    with open(caminho(arquivo), encoding="utf-8") as f:
        return json.load(f)


def salvar_json(arquivo, dados):
    with open(caminho(arquivo), "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)


def proximo_id(itens):
    return max((item["id"] for item in itens), default=0) + 1
