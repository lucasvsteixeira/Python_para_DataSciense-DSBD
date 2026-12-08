'''8) Uma loja oferece descontos de acordo com o valor total da compra. 
Solicite o nome do cliente e o valor da compra.'''

nome = input("Digite o seu nome completo: ")
valor_compra = float(input("Digite o valor total da compra realizada (R$): "))

if valor_compra < 100 and valor_compra > 0:
    desconto = 0.00
    print(f"Olá Sr.(a) {nome}, o valor da sua compra é R${valor_compra:.2f}. Infelizmente, você não tem direito a desconto.")
elif 100 <= valor_compra < 500:
    desconto = 0.05
    valor_desconto = valor_compra * desconto
    valor_final = valor_compra - valor_desconto
    print(f"Olá Sr.(a) {nome}, o valor da sua compra é R${valor_compra:.2f}. Você tem direito a um desconto de 5% (R${valor_desconto:.2f}). O valor final a pagar é R${valor_final:.2f}.")
elif 500 <= valor_compra < 1000:
    desconto = 0.10
    valor_desconto = valor_compra * desconto
    valor_final = valor_compra - valor_desconto
    print(f"Olá Sr.(a) {nome}, o valor da sua compra é R${valor_compra:.2f}. Você tem direito a um desconto de 10% (R${valor_desconto:.2f}). O valor final a pagar é R${valor_final:.2f}.")
elif valor_compra >= 1000:
    desconto = 0.15
    valor_desconto = valor_compra * desconto
    valor_final = valor_compra - valor_desconto
    print(f"Olá Sr.(a) {nome}, o valor da sua compra é R${valor_compra:.2f}. Você tem direito a um desconto de 15% (R${valor_desconto:.2f}). O valor final a pagar é R${valor_final:.2f}.")
else:
    print(f"Sr.(a) {nome}, o valor de compra inválido! Digite um valor maior que zero para a compra efetuada.")