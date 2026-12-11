# Armazenar as categorias fixas numa tupla
categorias = (
    "Sensores",
    "Motores elétricos",
    "Controladores industriais",
    "Inversores de frequência",
    "Equipamentos de automação"
)

# Exibir as categorias para o usuário
print("Categorias disponíveis:")
for i, categoria in enumerate(categorias, start=1):
    print(f"{i}. {categoria}")

# Solicitar ao usuário que escolha uma categoria
try:
    indice_escolhido = int(input("Escolha uma categoria pelo número correspondente: ")) - 1
    if 0 <= indice_escolhido < len(categorias):
        print(f"Você escolheu a categoria: {categorias[indice_escolhido]}")
    else:
        print("Índice inválido. Por favor, escolha um número correspondente a uma categoria.")
except ValueError:
    print("Entrada inválida. Por favor, digite um número.")