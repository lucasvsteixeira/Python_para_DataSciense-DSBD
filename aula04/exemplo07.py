# Exemplo com pandas e biblioteca plotly
import pandas as pd # Importar a biblioteca pandas
import plotly.express as px # Importar a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # Importar a base de dados
print(df.head(5))

# Grafico de Linha

dados = df.groupby("mes", as_index=False)["faturamento_rs"].sum()
dados = df.sort_values("mes")

fig = px.line(
    dados,
    x="mes",
    y="faturamento_rs",
    color = "produto",
   markers = True,
   title = "Evolução mensal do faturamento"
)

fig.show()