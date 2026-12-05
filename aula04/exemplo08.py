# Exemplo com pandas e biblioteca plotly
import pandas as pd # Importar a biblioteca pandas
import plotly.express as px # Importar a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # Importar a base de dados
print(df.head(5))

'''
dados = df.groupby("mes", as_index=False)["faturamento_rs"].sum()
dados = df.sort_values("mes")

fig = px.area(
    dados,
    x="mes",
    y="faturamento_rs",
    color = "produto",
    title = "Composição faturamento"
)
'''
fig = px.area(
    df,
    x = "mes",
    y = "faturamento_rs",
    color = "produto",
    title = "Composição do faturamento mensal"
)
fig.show()