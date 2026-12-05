# Exemplo com pandas e biblioteca plotly
import pandas as pd # Importar a biblioteca pandas
import plotly.express as px # Importar a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # Importar a base de dados
print(df.head(5))

#Histograma

fig = px.histogram(
    df,
    x = "unidades_vendidas",
    nbins = 20,
    title = "Distribuição das quantidades vendidas"
)

fig.show()