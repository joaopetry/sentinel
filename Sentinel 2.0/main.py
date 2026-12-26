from database import salvar_dados, carregar_dados
from scanner import registrar_arquivo, listar_arquivos
from metadata import analisar_metadados
arquivos = carregar_dados()
while True:
    print("\n===== SENTINEL 2.0 =====")
    print("1 Registrar arquivo")
    print("2 Listar arquivos")
    print("3 Salvar dados")
    print("4 Leitura de metadados")
    print("5 Sair")
    escolha = input("\nEscolha: ")
    if escolha == "1":
        registrar_arquivo(arquivos)
    elif escolha == "2":
        listar_arquivos(arquivos)
    elif escolha == "3":
        salvar_dados(arquivos)
    elif escolha == "4":
        arquivo = input("Insira o nome do arquivo: ")
        analisar_metadados(arquivo)
    elif escolha == "5":
        salvar_dados(arquivos)
        print("Encerrando Sentinel 2.0...")
        break
    else:
        print("Opção inválida!")
