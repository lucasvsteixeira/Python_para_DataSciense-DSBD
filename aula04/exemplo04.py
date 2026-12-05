# Exemplo com pandas e biblioteca plotly
import pandas as pd # Importar a biblioteca pandas
import plotly.express as px # Importar a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # Importar a base de dados
print(df.head(5))

# Grafico de pizza (setores)

dados = df.groupby("produto", as_index=False)["faturamento_rs"].sum()

fig = px.pie(
    dados,
    names = "produto",
    values = "faturamento_rs",
    title = "Participação no faturamento"
)

fig.show()