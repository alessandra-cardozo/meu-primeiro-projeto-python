import csv
import os

ARQUIVO = "clientes.csv"

# Função para garantir que o arquivo existe
def inicializar_arquivo():
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(["Nome", "Email", "Telefone"])  # cabeçalho

# Função para cadastrar cliente
def cadastrar_cliente():
    nome = input("Digite o nome do cliente: ")
    email = input("Digite o email do cliente: ")
    telefone = input("Digite o telefone do cliente: ")

    with open(ARQUIVO, "a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow([nome, email, telefone])

    print("✅ Cliente cadastrado com sucesso!\n")

# Função para listar clientes
def listar_clientes():
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        leitor = csv.reader(f)
        next(leitor)  # pula o cabeçalho
        print("\n--- Lista de Clientes ---")
        for i, linha in enumerate(leitor, start=1):
            print(f"{i}. Nome: {linha[0]}, Email: {linha[1]}, Telefone: {linha[2]}")
        print("-------------------------\n")

# Função para editar cliente
def editar_cliente():
    listar_clientes()
    indice = int(input("Digite o número do cliente que deseja editar: "))

    linhas = []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        leitor = list(csv.reader(f))
        linhas = leitor

    if indice < 1 or indice >= len(linhas):
        print("❌ Cliente não encontrado.\n")
        return

    nome = input("Novo nome: ")
    email = input("Novo email: ")
    telefone = input("Novo telefone: ")

    linhas[indice][0] = nome
    linhas[indice][1] = email
    linhas[indice][2] = telefone

    with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerows(linhas)

    print("✅ Cliente atualizado com sucesso!\n")

# Função para excluir cliente
def excluir_cliente():
    listar_clientes()
    indice = int(input("Digite o número do cliente que deseja excluir: "))

    linhas = []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        leitor = list(csv.reader(f))
        linhas = leitor

    if indice < 1 or indice >= len(linhas):
        print("❌ Cliente não encontrado.\n")
        return

    linhas.pop(indice)

    with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerows(linhas)

    print("✅ Cliente excluído com sucesso!\n")

# Programa principal
def menu():
    inicializar_arquivo()
    while True:
        print("=== Cadastro de Clientes ===")
        print("1 - Cadastrar novo cliente")
        print("2 - Listar clientes")
        print("3 - Editar cliente")
        print("4 - Excluir cliente")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            editar_cliente()
        elif opcao == "4":
            excluir_cliente()
        elif opcao == "5":
            print("Encerrando programa. Até logo!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.\n")

if __name__ == "__main__":
    menu()
