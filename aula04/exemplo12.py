# Exemplo com pandas e biblioteca plotly
import pandas as pd # Importar a biblioteca pandas
import plotly.express as px # Importar a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # Importar a base de dados
print(df.head(5))

# Gráfico de dispersão

fig = px.scatter(
    df,
    x = "unidades_vendidas",
    y = "faturamento_rs",
    color = "produto",
    title = "Quantidade vendida x Faturamento"
)

fig.show()