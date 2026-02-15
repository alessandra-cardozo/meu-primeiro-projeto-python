# ===============================================================
# ORGANIZAÇÃO DO PROJETO – EXPLICAÇÃO PARA INICIANTE
#
# Estrutura da pasta do projeto:
#
# MEU-PRIMEIRO-PROJETO-PYTHON
# ├── codigoscsv.py
# ├── dados.csv
# ├── dados.txt
# ├── script.py
# └── variavel.py
#
# REGRA IMPORTANTE:
# Apenas arquivos com extensão .py são executados pelo Python.
# Arquivos .csv e .txt NÃO são executados, eles servem apenas
# para armazenar dados.
#
# PAPEL DE CADA ARQUIVO:
#
# 1) codigoscsv.py
#    - Arquivo PRINCIPAL do projeto
#    - É este arquivo que deve ser executado no VS Code
#    - Ele:
#        • Pede o nome do usuário
#        • Pede a linguagem de programação favorita
#        • Lê o arquivo dados.csv
#        • Verifica se os dados já existem
#        • Evita salvar dados repetidos
#        • Salva novos dados no CSV
#
# 2) dados.csv
#    - Funciona como um "banco de dados simples"
#    - Guarda os nomes e linguagens cadastrados
#    - NÃO é executado
#    - Pode ser aberto no VS Code, Excel ou Google Sheets
#
# 3) dados.txt
#    - Arquivo de texto simples
#    - Não interfere no funcionamento do CSV
#    - Pode ser apagado se não estiver sendo usado
#
# 4) script.py e variavel.py
#    - Arquivos de teste ou estudo
#    - Só executam se forem rodados manualmente
#    - Não interferem no codigoscsv.py
#
# COMO EXECUTAR O PROGRAMA:
#
# Opção 1 (mais fácil):
# - Abrir o arquivo codigoscsv.py
# - Clicar no botão ▶️ "Run Python File"
#
# Opção 2 (pelo terminal):
# - Digitar: python codigoscsv.py
#
# OBSERVAÇÃO IMPORTANTE:
# Você NÃO precisa rodar todos os arquivos.
# Basta rodar apenas o arquivo principal (codigoscsv.py).
# ===============================================================


# Importa as bibliotecas necessárias
import csv
import os

# Nome do arquivo CSV
nome_arquivo = "dados.csv"

# Lista onde vamos guardar os dados que já existem no CSV
dados_existentes = []

# Se o arquivo já existir, vamos ler os dados dele
if os.path.isfile(nome_arquivo):
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        next(leitor, None)  # Pula o cabeçalho
        for linha in leitor:
            dados_existentes.append(linha)

# Pede os dados ao usuário
nome = input("Digite o seu nome: ").strip()
linguagem = input("Qual sua linguagem de programação favorita? ").strip()

# Verifica se o nome + linguagem já existem no CSV
if [nome, linguagem] in dados_existentes:
    print("⚠️ Esses dados já existem no arquivo. Nada foi salvo.")
else:
    # Abre o arquivo no modo adicionar
    with open(nome_arquivo, "a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)

        # Se o arquivo não existir ou estiver vazio, cria o cabeçalho
        if os.stat(nome_arquivo).st_size == 0:
            escritor.writerow(["Nome", "Linguagem de Programação Favorita"])

        # Salva os novos dados
        escritor.writerow([nome, linguagem])

    print("✅ Dados salvos com sucesso no arquivo dados.csv!")
