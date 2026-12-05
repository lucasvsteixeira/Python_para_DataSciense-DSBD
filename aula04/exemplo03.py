# Exemplo com pandas e biblioteca plotly
import pandas as pd # Importar a biblioteca pandas
import plotly.express as px # Importar a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # Importar a base de dados
print(df.head(5))

cores_produtos = {
    "CLP" : "#2563EB",
    "Inversor de frequência": "#1488A6",
    "Motor elétrico": "#F59E08",
    "Produto A": "#8B5CF6",
    "Sensor indutivo":"#EF4444"
}

# Criar o agrupamento de valores quantidade vendidas por produtos
dados1 = df.groupby("produto", as_index=False)["unidades_vendidas"].sum()

# Criar a variável figura para armazenar o gráfico - Gráfico de barras horizontal
fig = px.bar(
    dados1,
    x="unidades_vendidas",
    y="produto",
    color = "produto",
    orientation = "h",
    title = "Quantidade vendida por produto",
    color_discrete_map= cores_produtos,
    text_auto = True
)

# color_discrete_map para definir as cores do gráfico conforme o dicionario criado

fig.show()