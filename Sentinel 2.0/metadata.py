import os
import json
from datetime import datetime


def obter_tamanho(arquivo):
    if os.path.isfile(arquivo):
        return os.path.getsize(arquivo) / 1024
    else:
        return None


def obter_extensao(arquivo):
    if os.path.isfile(arquivo):
        return os.path.splitext(arquivo)[1]
    else:
        return None


def obter_data_modificacao(arquivo):
    if os.path.isfile(arquivo):
        return datetime.fromtimestamp(os.path.getmtime(arquivo))
    else:
        return None


def obter_nome(arquivo):
    if os.path.isfile(arquivo):
        return os.path.basename(arquivo)
    else:
        return None


def obter_data_acesso(arquivo):
    if os.path.isfile(arquivo):
        return datetime.fromtimestamp(os.path.getatime(arquivo))
    else:
        return None


def obter_data_criacao(arquivo):
    if os.path.isfile(arquivo):
        return datetime.fromtimestamp(os.path.getctime(arquivo))
    else:
        return None


def analisar_metadados(arquivo):
    nome = obter_nome(arquivo)
    extensao = obter_extensao(arquivo)
    tamanho = obter_tamanho(arquivo)
    modificacao = obter_data_modificacao(arquivo)
    acesso = obter_data_acesso(arquivo)
    criacao = obter_data_criacao(arquivo)
    dados = {
        "nome": nome,
        "extensao": extensao,
        "tamanho": tamanho,
        "data_modificacao": modificacao.strftime("%d/%m/%Y %H:%M:%S"),
        "data_acesso": acesso.strftime("%d/%m/%Y %H:%M:%S"),
        "data_criacao": criacao.strftime("%d/%m/%Y %H:%M:%S")
    }
    caminho_json = "historico_metadados.json"
    try:
        with open(caminho_json, "r", encoding="utf-8") as arquivo_json:
            historico = json.load(arquivo_json)

    except FileNotFoundError:
        historico = []

    except json.JSONDecodeError:
        print("Erro: histórico JSON inválido!")
        return

    historico.append(dados)

    with open(caminho_json, "w", encoding="utf-8") as arquivo_json:
        json.dump(historico, arquivo_json, indent=4, ensure_ascii=False)

    print(f"\nNome: {nome}")
    print(f"Tipo do arquivo: {extensao}")
    print(f"Tamanho: {tamanho:.2f} KB")
    print(f"Data de modificacao: {modificacao.strftime('%d/%m/%Y  %H:%M:%S')}")
    print(f"Data de acesso: {acesso.strftime('%d/%m/%Y  %H:%M:%S')}")
    print(f"Data de criacao: {criacao.strftime('%d/%m/%Y  %H:%M:%S')}")
