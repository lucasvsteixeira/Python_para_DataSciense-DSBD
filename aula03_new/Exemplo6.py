# LISTAS COM ESTRUTURA DE REPETIÇÃO
# Cadastrando vendas e verificando se atingiram a meta

vendas = [] # Criar a lista "vendas"

for i in range(5): # Solicitar ao usuário que digite o valor da venda e adiociona à lista
    valor = float(input('Digite o valor da venda: ')) # Adicionar o valor da venda do usuário
    vendas.append(valor) # Adicionar o valor da venda à lista
print("Vendas cadastradas:",vendas) #Exibir a lista de vendas cadastradas no terminal

for valor in vendas: # Verificar se cada venda atingiu a meta de R$ 300,0
    if valor >= 300: # Verificar se o valor da venda é maior ou igual a 300
        print(f"Venda acima da meta: R${valor:.2f}") # Exibe no terminal que a venda atingiu a meta com duas casas decimais
    else: # Caso contrário
        print(f"Venda abaixo da meta: R${valor:.2f}") # Exibe no terminal que a venda não atingiu a meta com duas casas decimais

