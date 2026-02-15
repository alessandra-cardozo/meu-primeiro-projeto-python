import pandas as pd
import plotly.express as px
import webbrowser

# Carregar dados
df = pd.read_csv("https://raw.githubusercontent.com/vqrca/dashboard_salarios_dados/refs/heads/main/dados-imersao-final.csv")

# Filtrar dados (exemplo: apenas 2023 e Cientistas de Dados)
df_filtrado = df[(df['ano'] == 2023) & (df['cargo'] == 'Data Scientist')]

# Gráfico de distribuição de salários
grafico_hist = px.histogram(
    df_filtrado,
    x='usd',
    nbins=30,
    title="Distribuição de salários anuais (Data Scientist - 2023)"
)

# Salvar gráfico em arquivo HTML
grafico_hist.write_html("grafico_salarios.html")

print("✅ Análise concluída! Abra o arquivo grafico_salarios.html no navegador.")

# Abre o arquivo no navegador automaticamente
webbrowser.open("grafico_salarios.html")
