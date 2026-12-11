# Criar o dicionário para armazenar os dados da venda numa lista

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

faturamento_total = 0
quantidade_total = 0


print("\n=== RESUMO DAS VENDAS ===") # Exibe o resumo das vendas cadastradas
for i, venda in enumerate(vendas, start=1):
    total_venda = venda['quantidade'] * venda['preco_unitario'] # Calcula o total da venda multiplicando a quantidade pelo preço unitário

    faturamento_total += total_venda # Acumula o faturamento total somando o total da venda atual
    quantidade_total += venda['quantidade'] # Acumula a quantidade total de produtos vendidos somando a quantidade da venda atual

# Exibe os detalhes de cada venda cadastrada
    print(f"\nVenda {i}:") 
    print(f"  Produto: {venda['produto']}")
    print(f"  Quantidade: {venda['quantidade']}")
    print(f"  Preço Unitário: R$ {venda['preco_unitario']:.2f}")
    print(f"  Total da Venda: R$ {total_venda:.2f}")

# Exibe o resumo final com o faturamento total e a quantidade total de produtos vendidos
print("\n=== RESUMO FINAL ===")
print(f"Faturamento Total: R$ {faturamento_total:.2f}")
print(f"Quantidade Total de Produtos Vendidos: {quantidade_total} unidades")