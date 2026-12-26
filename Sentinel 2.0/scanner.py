import os
from metadata import (
    obter_nome,
    obter_tamanho,
    obter_extensao,
    obter_data_acesso,
    obter_data_criacao,
    obter_data_modificacao
)
arquivos = []


def registrar_arquivo(arquivos):
    caminho = input("Insira o caminho do arquivo: ").strip()
    if caminho == "":
        print("Caminho inválido, tente novamente")
        return
    caminho = os.path.abspath(os.path.expanduser(caminho))
    if not os.path.isfile(caminho):
        print("Arquivo não encontrado")
        return
    for registro in arquivos:
        if registro["caminho"] == caminho:
            print("Arquivo já cadastrado!")
            return
    novo_arquivo = {
        "nome": obter_nome(caminho),
        "extensao": obter_extensao(caminho),
        "caminho": caminho,
        "tamanho": obter_tamanho(caminho),
        "data_acesso": obter_data_acesso(caminho).isoformat(),
        "data_criacao": obter_data_criacao(caminho).isoformat(),
        "data_modificacao": obter_data_modificacao(caminho).isoformat()
    }
    arquivos.append(novo_arquivo)
    print("Arquivo registrado!")


def listar_arquivos(arquivos):
    if len(arquivos) == 0:
        print("Nenhum arquivo cadastrado")
        return
    for arquivo in arquivos:
        print("----------------")
        print(f"Nome do arquivo: {arquivo['nome']}")
        print(f"Extensao: {arquivo['extensao']}")
        print(f"Tamanho: {arquivo['tamanho']}")
        print(f"Data de acesso: {arquivo['data_acesso']}")
        print(f"Data de criacao: {arquivo['data_criacao']}")
        print(f"Data de modificacao: {arquivo['data_modificacao']}")
        print("----------------")
