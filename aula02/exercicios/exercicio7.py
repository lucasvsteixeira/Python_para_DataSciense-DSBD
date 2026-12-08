'''7) Desenvolva um programa que solicite dois números e uma operação 
matemática (+, -, * ou /). Utilize estruturas condicionais para identificar 
a operação e apresentar o resultado. Caso o usuário escolha uma 
divisão por zero, exiba uma mensagem de erro. 
'''

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
operacao = input("Digite a operação desejada [ Adição(+), Subtração(-), Multiplicação(*), Divisão(/) ): ")

if operacao == "+":
    resultado = a + b
    print(f"O resultado da adição é: {resultado:.2f}")
elif operacao == "-":
    resultado = a - b
    print(f"O resultado da subtração é: {resultado:.2f}")
elif operacao == "*":
    resultado = a * b
    print(f"O resultado da multiplicação é: {resultado:.2f}")
elif operacao == "/":
    if b != 0:
        resultado = a / b
        print(f"O resultado da divisão é: {resultado:.2f}")
    else:
        print("Erro: Divisão por zero não é permitida, digite um número diferente de zero para o segundo número.")
