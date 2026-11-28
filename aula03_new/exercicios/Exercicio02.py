# Exercicio 2

vendas = [] # Criação da lista 'vendas'

for i in range(5): # Solicitação dos valores ao usuário e adiciona à lista
    valor = float(input('Digite o valor da venda: ')) # Adicionar o valor da venda do usuário
    vendas.append(valor) # Adicionar o valor da venda à lista

quantidade = len(vendas) # Comando para calcular a quantidade do elemento
total = sum(vendas)
media = total/quantidade
maior = max(vendas)
menor = min(vendas) 

print("Vendas cadastradas:",vendas) #Exibir a lista de vendas cadastradas no terminal
print(f'Quantidade de vendas concluídas: {quantidade}') # Exibe a quantidade de vendas realizadas.

print(f'Total Geral de Vendas: R$ {total:.2f}') # Exibe o total de vendas 
print(f'Quantidade de Vendas efetuadas: {quantidade}') # Exibe a quantidade de elementos
print(f'Média de Vendas: {media:.2f}')
print(f'Maior Venda efetuada: R$ {maior:.2f}')
print(f'Menor Venda efetuada: R$ {menor:.2f}')