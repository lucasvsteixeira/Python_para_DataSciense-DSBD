'''10) Uma empresa deseja analisar o desempenho mensal de seus 
vendedores.Desenvolva um programa que solicite o nome de um 
vendedor, sua meta mensal e o valor total vendido.'''

nome = input("Informe o nome completo do vendedor: ").strip()
meta = float(input("Digite o valor da meta de vendas do vendedor (R$): "))
valor_venda = float(input("Digite o valor total das vendas realizadas pelo vendedor (R$): "))


if not nome or meta <= 0 or valor_venda < 0:
    print(f"Os dados inseridos para o colaborador {nome or 'não informado'} são inválidos.")
else:
    meta_atingida = valor_venda / meta
    percentual_atingido = meta_atingida * 100

    if meta_atingida < 0.8:
        desempenho = "Abaixo da Meta!"
    elif meta_atingida < 1:
        desempenho = "Próximo da Meta!"
    elif meta_atingida < 1.2:
        desempenho = "Meta Atingida!"
    else:
        desempenho = "Meta Superada!"
    print(f"O colaborador {nome} alcançou o valor de venda em R$ {valor_venda:.2f} e atingiu {percentual_atingido:.2f}% da meta de vendas estabelecida R$ {meta:.2f}. Desempenho: {desempenho}")