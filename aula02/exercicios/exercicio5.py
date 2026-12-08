litros = float(input("Digite a quantidade de litros vendidos: "))
tipo = input("Digite o tipo de combustível (E - Etanol, G - Gasolina, D - Diesel) : ").strip().upper()

if tipo == "E":
    preco_litro = 1.70
    desconto = 0.04 if litros >= 15 else 0.03
elif tipo == "D":
    preco_litro = 2.00
    desconto = 0.05 if litros >= 15 else 0.03
elif tipo == "G":
    preco_litro = 4.50
    desconto = 0.03 if litros >= 20 else 0.0
else:
    print("Tipo de combustível inválido.")
    preco_litro = None

if preco_litro is not None:
    valor_bruto = litros * preco_litro
    valor_desconto = valor_bruto * desconto
    valor_final = valor_bruto - valor_desconto

    print(f"Valor bruto: R${valor_bruto:.2f}")
    print(f"Desconto ({desconto*100:.0f}%): R${valor_desconto:,.2f}")
    print(f"Valor a pagar: R${valor_final:,.2f}")
