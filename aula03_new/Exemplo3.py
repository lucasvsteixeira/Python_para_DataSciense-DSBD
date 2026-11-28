# Solicita-se ao usuário que digite a quantidade de máquinas a serem analisadas e converte a entrada para um número inteiro
quantidade = int(input("Quantas máquinas deseja analisar? ")) 
soma = 0 # Inicializa-se a variável 'soma' com o valor 0 para armazenar a soma das temperaturas
alertas = 0 # Inicializa-se a variável 'alertas' com o valor 0 para contar a quantidade de alertas de temperatura elevada
# Loop que itera de 0 até que a quantidade de máquinas digitada pelo usuário

for i in range(quantidade):
    temperatura = float(
        input(f"Temperatura da máquina {i+1}: ")
        # Solicita-se ao usuário que digite a temperatura da máquina e converte a entrada para float
    )
    soma += temperatura # Adiciona-se a temperatura digitada à variável 'soma' para calcular a soma total das temperaturas

    if temperatura > 80: # Verifica-se se a temperatura digitada é maior que 80
        alertas += 1 # Incrementa-se a variável 'alertas' em 1 para contar a quantidade de alertas de temperatura elevada
        print("ALERTA: temperatura elevada!") # Exibe-se a mensgem de alerta se a temperatura digitada for maior que 80
    else: # Se a temperatura digitada for menor ou igual a 80, exibe-se a mensagem de temperatura normal
        print("Temperatura normal.") # Exibe-se a mensagem de temperatura normal se a temperatura digitada for menor ou igual a 80

if quantidade > 0: # Verifica-se a quantidade de máquinas digitada pelo usuário é maior que 0
    media = soma / quantidade # Calcula-se a média das temperaturas dividindo a soma total pela qtdade de máqs. digitada pelo usuário
    # Exibe-se a temperatura média formatada com duas casas decimais utilizando f-string para formatação da saída
    print(f"Temperatura média: {media:.2f} °C")
    # Exibe-se a qtdade de alertas de temp. elevada usando f-string p/ formatação da saída
    print(f"Quantidade de alertas: {alertas}")
# Se a qtdade de máqs. digitada pelo usuário for menor ou igual a 0, exibe-se a mensagem informando que nenhuma máquina foi analisada
else:
    # Exibe-se mensagem informando que nenhuma máq. foi analisada se a qtdade de máqs. digitada pelo usuário for menor ou igual a 0
    print("Nenhuma máquina analisada.")