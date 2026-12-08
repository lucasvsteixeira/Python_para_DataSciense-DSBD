'''3) Escreva um programa que leia valores médios de preços de um modelo 
de carro por 3 anos consecutivos e exiba o valor mais alto e mais baixo 
entre esses três anos'''

ano1 = float(input("Digite o valor médio do carro no primeiro ano: "))
ano2 = float(input("Digite o valor médio do carro no segundo ano: "))
ano3 = float(input("Digite o valor médio do carro no terceiro ano: "))

if ano1 > ano2 and ano1 > ano3 and ano2 < ano3:
    print(f'O valor mais alto é {ano1:.2f} e o valor mais baixo é {ano2:.2f}')

elif ano2 > ano1 and ano2 > ano3 and ano1 < ano3:
    print(f'O valor mais alto é {ano2:.2f} e o valor mais baixo é {ano1:.2f}')

else:
    print(f'O valor mais alto é {ano3:.2f} e o valor mais baixo é {min(ano1, ano2):.2f}')