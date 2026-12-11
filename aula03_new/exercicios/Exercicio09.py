# Definir as funções para cadastrar vendas e calcular o faturamento total

def calcular_faturamento(vendas):
    total = 0
    for venda in vendas:
        total += venda['quantidade'] * venda['preco_unitario']
    return total

def calcular_quantidade_total(vendas):
    total = 0
    for venda in vendas:
        total += venda['quantidade']
    return total

def calcular_ticket_medio(vendas):
    if len(vendas) == 0:
        return 0
    return calcular_faturamento(vendas) / len(vendas)

# Identificar a maior venda e o valor total da maior venda
def identificar_maior_venda(vendas): # Função para identificar a maior venda e o valor total da maior venda
    if not vendas:
        return None, 0

    produto_maior = vendas[0]["produto"]
    maior_valor = vendas[0]["quantidade"] * vendas[0]["preco_unitario"]
    
    for venda in vendas[1:]: # Loop para percorrer as vendas a partir da segunda venda
        valor = venda["quantidade"] * venda["preco_unitario"]
        if valor > maior_valor: # Verifica se o valor da venda atual é maior que o maior valor encontrado até agora
            maior_valor = valor
            produto_maior = venda["produto"]    
    return produto_maior, maior_valor

vendas = []

print ("=== CADASTRO DE VENDAS ===")

for i in range(3):  # Loop para cadastrar as informações das vendas
    print(f"\nVenda {i + 1}:") # Exibe o número da venda atual  
    nome = input("Digite o nome do Produto: ") #Solicita ao usuário o nome do produto
    quantidade = int(input("Digite a quantidade vendida: ")) # Solicita ao usuário a quantidade vendida do produto  
    preco = float(input("Digite o preço unitário do produto: R$ ").replace(",", ".")) # Solicita ao usuário o preço unitário do produto e converte para float, substituindo vírgula por ponto

    venda = {
        "produto": nome,
        "quantidade": quantidade,
        "preco_unitario": preco,
    } # Cria um dicionário para armazenar os dados da venda atual

    vendas.append(venda)  # Adiciona a venda à lista de vendas

print("\n=== RESUMO DAS VENDAS ===") # Exibe o resumo das vendas cadastradas
for i, venda in enumerate(vendas, start=1):
    total_venda = venda['quantidade'] * venda['preco_unitario'] # Calcula o total da venda multiplicando a quantidade pelo preço unitário

# Exibe os detalhes de cada venda cadastrada
    print(f"\nVenda {i}:") 
    print(f"  Produto: {venda['produto']}")
    print(f"  Quantidade: {venda['quantidade']}")
    print(f"  Preço Unitário: R$ {venda['preco_unitario']:.2f}")
    print(f"  Total da Venda: R$ {total_venda:.2f}")

# Exibe o resumo final com o faturamento total e a quantidade total de produtos vendidos
print("\n=== RESUMO FINAL ===")
print(f"Faturamento Total: R$ {calcular_faturamento(vendas):.2f}")
print(f"Quantidade Total de Produtos Vendidos: {calcular_quantidade_total(vendas)} unidades")
print(f"Ticket Médio: R$ {calcular_ticket_medio(vendas):.2f}")

produto, valor = identificar_maior_venda(vendas) # Chama a função para identificar a maior venda e o valor total da maior venda
print(f"Maior Venda: Produto {produto} com valor total de R$ {valor:.2f}") # Exibe o produto da maior venda e o valor total da maior venda