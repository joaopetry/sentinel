import json


def salvar_dados(arquivos):
    with open("database.json", "w") as caminho:
        json.dump(arquivos, caminho, indent=4)
    print("Dados salvos!")


def carregar_dados():
    try:
        with open("database.json", "r") as arquivo:
            arquivos = json.load(arquivo)
        print("Dados carregados!")
        return arquivos
    except FileNotFoundError:
        arquivos = []
        print("Banco de dados não existente.")
        return []
