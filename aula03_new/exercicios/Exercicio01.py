# Exercicio 1

vendas = [] # Criação da lista 'vendas'

for i in range(5): # Solicitação dos valores ao usuário e adiciona à lista
    valor = float(input('Digite o valor da venda: ')) # Adicionar o valor da venda do usuário
    vendas.append(valor) # Adicionar o valor da venda à lista

quantidade = len(vendas) # Comando para calcular a quantidade do elemento

print("Vendas cadastradas:",vendas) #Exibir a lista de vendas cadastradas no terminal
print(f'Quantidade de vendas concluídas: {quantidade}') # Exibe a quantidade de vendas realizadas
