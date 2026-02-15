# Importamos as bibliotecas necessárias
import streamlit as st
import pandas as pd

# Nome do arquivo CSV onde os dados serão salvos
ARQUIVO = "clientes.csv"

# Título da página
st.title("📋 Cadastro de Clientes")

# --- FORMULÁRIO DE CADASTRO ---

# Usamos colunas para organizar os campos lado a lado
col1, col2 = st.columns(2)

# Campo de texto para o nome (na primeira coluna)
nome = col1.text_input("Digite o nome do cliente")

# Campo de texto para o endereço (na segunda coluna)
endereco = col2.text_input("Digite o endereço")

# Campo para data de nascimento (abaixo das colunas)
data_nascimento = st.date_input("Escolha a data de nascimento")

# Campo para tipo de cliente (radio button)
tipo = st.radio("Tipo de cliente", ["Pessoa física", "Pessoa jurídica"])

# Botão para cadastrar cliente
if st.button("Cadastrar cliente"):
    # Criamos um DataFrame com os dados do novo cliente
    novo_cliente = pd.DataFrame([[nome, endereco, data_nascimento, tipo]],
                                columns=["Nome", "Endereço", "Data de Nascimento", "Tipo"])
    try:
        # Tentamos ler o arquivo existente
        df = pd.read_csv(ARQUIVO)
        # Concatenamos o novo cliente com os já existentes
        df = pd.concat([df, novo_cliente], ignore_index=True)
    except FileNotFoundError:
        # Se o arquivo não existir, criamos um novo com apenas esse cliente
        df = novo_cliente
    
    # Salvamos o DataFrame atualizado no CSV
    df.to_csv(ARQUIVO, index=False)
    
    # Mensagem de sucesso
    st.success("✅ Cliente cadastrado com sucesso!")

# --- LISTAGEM DE CLIENTES ---

# Usamos um expansor para esconder/mostrar a tabela
with st.expander("📑 Clientes cadastrados"):
    try:
        # Lemos os dados do arquivo
        df = pd.read_csv(ARQUIVO)
        # Exibimos a tabela ocupando toda a largura disponível
        st.dataframe(df, use_container_width=True)
    except FileNotFoundError:
        # Caso ainda não exista nenhum cliente cadastrado
        st.info("Nenhum cliente cadastrado ainda.")
