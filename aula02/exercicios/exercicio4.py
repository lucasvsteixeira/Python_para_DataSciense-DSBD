'''4) Escreva um programa que pergunte o preço de três produtos e indique 
qual o produto com menor preço'''

preco1 = float(input("Digite o valor do produto 1 (R$): "))
preco2 = float(input("Digite o valor do produto 2 (R$): "))
preco3 = float(input("Digite o valor do produto 3 (R$): "))

if preco1 < preco2 and preco1 < preco3:
    print(f'O produto 1 é com o menor preço: R${preco1:.2f}')
elif preco2 < preco1 and preco2 < preco3:
    print(f'O produto 2 é com o menor preço: R${preco2:.2f}')
else:
    print(f'O produto 3 é com o menor preço: R${preco3:.2f}')

