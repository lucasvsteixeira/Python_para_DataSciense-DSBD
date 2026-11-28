# Criar a lista de vendas

vendas =[150,280,350,120,500]

# calcular o total da soma dos elementos da lista
total = sum(vendas)
quantidade = len(vendas) # o comando calcula a quantidade de elementos na lista
media = total/quantidade # cálculo da média
maior = max(vendas) # retorna o maior valor
menor = min(vendas) # retorna o menor valor
print(f'Total: R$ {total:.2f}') # Exibe o total de vendas 
print(f'Quantidade: {quantidade}') # Exibe a quantidade de elementos
print(f'Média: {media:.2f}')
print(f'Maior venda: R$ {maior:.2f}')
print(f'Menor venda: R$ {menor:.2f}')