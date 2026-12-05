# Exemplo com pandas e biblioteca plotly
import pandas as pd # Importar a biblioteca pandas
import plotly.express as px # Importar a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # Importar a base de dados
print(df.head(5))

# Criar o agrupamento de valores do faturamento dos produtos e realização da soma
dados = df.groupby("produto", as_index=False)["faturamento_rs"].sum()

# Criar a variável figura para armazenar o gráfico
fig = px.bar(
    dados,
    x="produto",
    y="faturamento_rs",
    color = "produto",
    title = "Faturamento Total por Produto",
    text_auto = True
)

fig.update_layout(
    title_font_size = 36,
    xaxis_title_font_size = 30,
    yaxis_title_font_size = 30,
    xaxis_tickfont_size = 26,
    yaxis_tickfont_size = 26,
    legend_font_size = 26,
    legend_title_font_size = 28
)
fig.update_traces(textfont_size=30)
fig.show()