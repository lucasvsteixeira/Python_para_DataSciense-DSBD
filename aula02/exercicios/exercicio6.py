'''dados de vendas anuais para ajudar a diretoria na tomada de decisão. O código precisa
coletar os dados de quantidade de venda durante os anos de 2022 e 2023 e fazer um
cálculo de variação percentual. A partir do valor da variação, deve ser enviada às
seguintes sugestões:
● Para variação acima de 20%: bonificação para o time de vendas.
● Para variação entre 2% e 20%: pequena bonificação para time de vendas.
● Para variação entre 2% e -10%: planejamento de políticas de incentivo às vendas.
● Para bonificações abaixo de -10%: corte de gastos.
'''

ano1 = int(input("Digite a quantidade de vendas do ano 2022: "))
ano2 = int(input("Digite a quantidade de vendas do ano 2023: "))

var = (ano2 - ano1) / ano1 
var1 = var * 100
print(f"A variação percentual de vendas entre 2023 a 2022 é: {var1:.2f}%")

if var > 0.2 :
    print("A empresa deverá pagar a bonificação para o time de vendas.")
elif var > 0.02 and var <= 0.2:
    print("A empresa deverá pagar uma pequena bonificação para o time de vendas.")
elif var <= 0.02 and var > -0.1:
    print("A empresa deverá executar o planejamento de políticas de incentivos às vendas.")
else:
    print("A empresa deverá executar a contenção de gastos.")