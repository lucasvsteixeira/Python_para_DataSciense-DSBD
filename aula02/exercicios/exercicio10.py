nome = input("Informe o nome completo do vendedor: ")
meta = float(input("Digite o valor da meta de vendas do vendedor (R$): "))
valor_venda = float(input("Digite o valor total das vendas realizadas pelo vendedor (R$): "))

meta_atingida = (valor_venda / meta)
a = meta_atingida * 100

if meta_atingida < 0.8:
    print(f"O colaborador Sr.(a) {nome}, tem como meta de vendas o valor de R${meta:.2f}. O valor total das vendas realizadas no período é de R${valor_venda:.2f}. A meta atingida foi de {a:.2f}%. Desempenho de vendas: Abaixo da Meta!")
elif meta_atingida >= 0.8 and meta_atingida < 1:
    print(f"O colaborador Sr.(a) {nome}, tem como meta de vendas o valor de R${meta:.2f}. O valor total das vendas realizadas no período é de R${valor_venda:.2f}. A meta atingida foi de {a:.2f}%. Desempenho de vendas: Próximo da Meta!")
elif meta_atingida >= 1 and meta_atingida < 1.2:
    print(f"O colaborador Sr.(a) {nome}, tem como meta de vendas o valor de R${meta:.2f}. O valor total das vendas realizadas no período é de R${valor_venda:.2f}. A meta atingida foi de {a:.2f}%. Desempenho de vendas: Meta Atingida!")
elif meta_atingida >= 1.2:
    print(f"O colaborador Sr.(a) {nome}, tem como meta de vendas o valor de R${meta:.2f}. O valor total das vendas realizadas no período é de R${valor_venda:.2f}. A meta atingida foi de {a:.2f}%. Desempenho de vendas: Meta Superada!")
else:
    if meta <= 0 or valor_venda < 0:
        print(f"Os dados inseridos para o colaborador {nome} são inválidos.")