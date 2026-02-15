import csv
import os

# Verifica se o arquivo já existe
arquivo_existe = os.path.isfile("dados.csv")

nome = input("Digite o seu nome: ")
linguagem = input("Qual sua linguagem de programação favorita? ")

with open("dados.csv", "a", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)

    # Se o arquivo NÃO existir, cria o cabeçalho
    if not arquivo_existe:
        escritor.writerow(["Nome", "Linguagem de Programação Favorita"])

    # Adiciona os dados
    escritor.writerow([nome, linguagem])

print("Dados salvos com sucesso!")

