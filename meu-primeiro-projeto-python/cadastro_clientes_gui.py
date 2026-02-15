import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os

ARQUIVO = "clientes.csv"

def inicializar_arquivo():
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(["Nome", "Endereço", "Data de Nascimento", "Tipo"])

def carregar_clientes():
    # Limpa tabela antes de recarregar
    for item in tabela.get_children():
        tabela.delete(item)

    with open(ARQUIVO, "r", encoding="utf-8") as f:
        leitor = csv.reader(f)
        next(leitor)  # pula cabeçalho
        for linha in leitor:
            tabela.insert("", "end", values=linha)

def cadastrar_cliente():
    nome = entry_nome.get()
    endereco = entry_endereco.get()
    data_nascimento = entry_data.get()
    tipo = var_tipo.get()

    if nome == "" or endereco == "" or data_nascimento == "" or tipo == "":
        messagebox.showerror("Erro", "Preencha todos os campos!")
        return

    with open(ARQUIVO, "a", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow([nome, endereco, data_nascimento, tipo])

    messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")

    entry_nome.delete(0, tk.END)
    entry_endereco.delete(0, tk.END)
    entry_data.delete(0, tk.END)
    var_tipo.set("")

    carregar_clientes()  # atualiza tabela

# Inicializa arquivo
inicializar_arquivo()

# Janela principal
root = tk.Tk()
root.title("Cadastro de Clientes")
root.geometry("700x500")
root.configure(bg="#f0f8ff")

# Título
titulo = tk.Label(root, text="Cadastro de Clientes", font=("Arial", 16, "bold"), bg="#f0f8ff", fg="#333")
titulo.pack(pady=10)

# Frame para formulário
frame_form = tk.Frame(root, bg="#f0f8ff")
frame_form.pack(pady=10)

# Nome
tk.Label(frame_form, text="Nome:", bg="#f0f8ff", font=("Arial", 12)).grid(row=0, column=0, sticky="w")
entry_nome = tk.Entry(frame_form, width=40)
entry_nome.grid(row=0, column=1, padx=10, pady=5)

# Endereço
tk.Label(frame_form, text="Endereço:", bg="#f0f8ff", font=("Arial", 12)).grid(row=1, column=0, sticky="w")
entry_endereco = tk.Entry(frame_form, width=40)
entry_endereco.grid(row=1, column=1, padx=10, pady=5)

# Data de nascimento
tk.Label(frame_form, text="Data de nascimento (AAAA/MM/DD):", bg="#f0f8ff", font=("Arial", 12)).grid(row=2, column=0, sticky="w")
entry_data = tk.Entry(frame_form, width=40)
entry_data.grid(row=2, column=1, padx=10, pady=5)

# Tipo de cliente
tk.Label(frame_form, text="Tipo de cliente:", bg="#f0f8ff", font=("Arial", 12)).grid(row=3, column=0, sticky="w")
var_tipo = tk.StringVar()
tk.Radiobutton(frame_form, text="Pessoa física", variable=var_tipo, value="Pessoa física", bg="#f0f8ff").grid(row=3, column=1, sticky="w")
tk.Radiobutton(frame_form, text="Pessoa jurídica", variable=var_tipo, value="Pessoa jurídica", bg="#f0f8ff").grid(row=3, column=1, sticky="e")

# Botão
btn_cadastrar = tk.Button(root, text="Cadastrar cliente", command=cadastrar_cliente,
                          bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=20)
btn_cadastrar.pack(pady=10)

# Tabela de clientes
frame_tabela = tk.Frame(root)
frame_tabela.pack(pady=10, fill="both", expand=True)

colunas = ("Nome", "Endereço", "Data de Nascimento", "Tipo")
tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings")

for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=150)

tabela.pack(fill="both", expand=True)

carregar_clientes()

root.mainloop()
