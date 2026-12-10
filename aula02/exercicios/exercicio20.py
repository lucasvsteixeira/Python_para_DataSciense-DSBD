# 5) solicitar a temperatura de 10 máquinas, contar quantas ultrapassaram 80 °C e calcular a temperatura média.

quantidade_maquinas = 10 # quantidade de máquinas a serem solicitadas
soma_temperaturas = 0 # variável para armazenar a soma das temperaturas
maq_alerta = 0 # variável para contar as máquinas que ultrapassaram 80 °C

for i in range(quantidade_maquinas): # loop para solicitar a temperatura de cada máquina
    temperatura = float(input(f"Digite a temperatura da máquina {i + 1}: ")) # solicita a temperatura e converte para float
    soma_temperaturas += temperatura # adiciona a temperatura à soma total

    if temperatura > 80: # verifica se a temperatura ultrapassou 80 °C
        maq_alerta += 1 # incrementa o contador de máquinas que ultrapassaram 80 °C
        print("ALERTA: Temperatura acima do limite!")
    else:
        print("Temperatura dentro do limite.")

if quantidade_maquinas > 0: # verifica se a quantidade de máquinas é maior que zero para evitar divisão por zero
    media_temperatura = soma_temperaturas / quantidade_maquinas # calcula a média das temperaturas
    print(f"Temperatura média: {media_temperatura:.2f} °C") # exibe a temperatura média
    print(f"Quantidade de máquinas que ultrapassaram 80 °C: {maq_alerta}") # exibe a quantidade de máquinas que ultrapassaram 80 °C
else:
    media_temperatura = 0 # define a média como zero se não houver máquinas
    print("Nenhuma máquina registrada.")