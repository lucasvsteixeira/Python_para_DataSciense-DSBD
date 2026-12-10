# 2) Solicitar um número e apresentar sua tabuada de 1 a 10 utilizando for.

numero = int(input("Digite um número para ver sua tabuada: ")) # solicita um número ao usuário

print(f"Tabuada do {numero}:") # mostra a tabuada do número solicitado
for i in range(1, 11): # loop para mostrar a tabuada de 1 a 10
    resultado = numero * i # calcula o resultado da tabuada
    print(f"{numero} x {i} = {resultado}") # mostra o resultado da tabuada