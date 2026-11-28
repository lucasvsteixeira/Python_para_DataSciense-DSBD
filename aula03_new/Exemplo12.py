# Exibindo os elementos do dicionário

produto = {
    "codigo":101,
    "nome":"Notebook",
    "preco": 3500.00,
    "estoque":15
}

for chave, valor in produto.items():
    print(f"{chave}: {valor}")