# Exemplo LISTAS (lists):
vendas = [150.00, 280.00, 350.00, 120.00, 500.00] # Cria-se a lista chamada 'vendas'

print(vendas) # Exibe a lista no terminal

print(len(vendas)) # Verifica o tamanho da lista
print(vendas[4])
vendas.append (700.00) # Adiciona um novo elemento ao final da lista
print (vendas)
vendas.pop(2)
print(vendas)
vendas[3] = 720.00
print(vendas)
vendas.insert(3,875) # Adicionar na posição 3 o elemento 875
print (vendas)
vendas.remove(875) # remove - função p/ remover o valor da lista
vendas.pop(2) # pop - função remove pelo índice o elemento da lista
print(vendas)
vendas.sort() # ordenar em ordem crescente
print(vendas)
vendas.reverse()
print(vendas)