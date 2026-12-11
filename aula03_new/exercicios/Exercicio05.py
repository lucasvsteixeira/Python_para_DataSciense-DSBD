# Cria-se a lista do Dicionário para receber os dados de entrada
produto = {}

# Cadastro de produtos com entrada de dados pelo usuário
produto["codigo"] = input("Digite o código do produto: ")
produto["nome"] = input("Digite o nome do produto: ")
produto["categoria"] = input("Digite a categoria do produto: ")
produto["preco"] = float(input("Digite o Preço Unitário: R$ ").replace(",", "."))
produto["estoque"] = int(input("Digite a quantidade em estoque: "))

# Exibir os dados cadastrados
print("\n--- Dados do Produto Cadastrado ---")
print(f"Código........: {produto['codigo']}")
print(f"Nome..........: {produto['nome']}")
print(f"Categoria.....: {produto['categoria']}")
print(f"Preço Unitário: R$ {produto['preco']:.2f}")
print(f"Estoque.......: {produto['estoque']} unidades")