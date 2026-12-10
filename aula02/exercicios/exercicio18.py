# 3) solicitar 10 números e calcular a soma total. 

soma = 0 # variável para armazenar a soma total dos números solicitados

for i in range(1, 11): # loop para solicitar 10 números ao usuário
    numero = float(input(f"Digite o {i}º número: ")) # solicita um número ao usuário e converte para float
    soma += numero # adiciona o número digitado à soma total

print(f"A soma total é: {soma}") # Exibe a soma total dos números digitados pelo usuário