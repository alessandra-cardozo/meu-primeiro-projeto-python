📄 README.md (modelo didático)
markdown
# 📋 Cadastro de Clientes com Streamlit

Este projeto é um sistema simples de **cadastro de clientes** feito em **Python** usando a biblioteca **Streamlit**.  
Ele permite cadastrar clientes com nome, endereço, data de nascimento e tipo (Pessoa física ou Pessoa jurídica), e mostra todos os clientes cadastrados em uma tabela responsiva.

---

## 🚀 Tecnologias utilizadas
- Python 3.10+
- Streamlit (para criar a interface web)
- Pandas (para manipulação dos dados)

---

## 📂 Estrutura do projeto
meu-primeiro-projeto-python/
│
├── cadastro_clientes_web.py   # Código principal do sistema
├── clientes.csv               # Arquivo com os dados cadastrados (gerado automaticamente)
└── README.md                  # Este manual

Código

---

## 🛠️ Instalação

1. **Instale o Python** (se ainda não tiver).  
   Verifique com:
   ```bash
   python --version
Instale as bibliotecas necessárias:

bash
pip install streamlit pandas
▶️ Como executar localmente
Abra o terminal (VS Code ou Prompt de Comando).

Vá até a pasta do projeto:

bash
cd C:\Users\aless\Desktop\meu-primeiro-projeto-python
Rode o Streamlit:

bash
streamlit run cadastro_clientes_web.py
O navegador vai abrir automaticamente em:

Código
http://localhost:8501