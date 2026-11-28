# Exercicio 3

vendas = [] # Criação da lista 'vendas'

for i in range(6): # Solicitação dos valores ao usuário e adiciona à lista
    valor = float(input('Digite o valor da venda: ')) # Adicionar o valor da venda pelo usuário
    vendas.append(valor) # Adicionar o valor da venda à lista
print("Vendas cadastradas no sistema:",vendas) # Exibir a lista de vendas cadastradas no terminal

maior = []
menor = []

for valor in vendas: # Verificar se cada venda atingiu a meta de R$ 500,0
    if valor >= 500: # Verificar se o valor da venda é maior ou igual a 500,0
        maior.append(valor)
        # print(f"Venda acima da meta:", maior) # Exibe no terminal que a venda atingiu a meta com duas casas decimais
    else: # Caso contrário
        menor.append(valor)
    
print(f"Vendas que ficaram acima da meta (Meta: 500.0):", maior) # Exibe no terminal as vendas que atingiram a meta com duas casas decimais
print(f"Vendas que ficaram abaixo da meta (Meta: 500.0):", menor) # Exibe no terminal as vendas que não atingiram a meta com duas casas decimais

quantidade = len(vendas)
qtd_maior = len(maior)
qtd_menor = len(menor)
percentual = qtd_maior/quantidade


print(f'Dada a quantidade total de {quantidade} vendas, apenas {qtd_maior} vendas ficaram acima da meta de $500.0')
print(f'Equivalente a {percentual:.2f} % do total de vendas.')
