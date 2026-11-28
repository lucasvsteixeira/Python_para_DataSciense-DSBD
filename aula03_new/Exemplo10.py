# Lista de Tuplas

#Criação da lista 'vendas', em que o elemento é uma tupla contendo o nome do produto e seu valor

vendas=[
    ("Notebook", 3500), # Cria-se a tupla com o nome do produto e seu valor
    ("Mouse", 150),
    ("Monitor",1200),
    ("Teclado",250)
]

# Laço de repetiçãoi para percorrer a lista de tuplas e exibir o nome do produto e seu valor formatado com duas casas decimais
for produto, valor in vendas:
    print(f'{produto}: R$ {valor:.2f}')