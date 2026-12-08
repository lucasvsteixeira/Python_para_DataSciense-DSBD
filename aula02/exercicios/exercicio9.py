'''
9) Uma empresa deseja identificar o nível de consumo energético de 
suas máquinas.
Solicite o nome da máquina, sua potência em kW e a quantidade de horas 
de funcionamento. 
Calcule o consumo: Consumo = Potência * Horas
Classifique o resultado conforme faixas didáticas:
● Menos de 100 kWh: Baixo consumo.
● De 100 até menos de 300 kWh: Consumo moderado.
● 300 kWh ou mais: Alto consumo
'''

maquina = input("Informe o nome da máquina: ")
potencia = float(input("Digite o valor da potência da máquina em kW: "))
horas = float(input("Digite a quantidade de horas que a máquina funciona por dia: "))

consumo = potencia * horas

if consumo > 0 and consumo < 100:
    print(f"O consumo diário da máquina {maquina} é de {consumo:.2f} kWh. Classificação de consumo de energia: BAIXO.")
elif consumo >= 100 and consumo < 300:
    print(f"O consumo diário da máquina {maquina} é de {consumo:.2f} kWh. Classificação de consumo de energia: MODERADO.")
elif consumo > 300:
    print(f"O consumo diário da máquina {maquina} é de {consumo:.2f} kWh. Classificação de consumo de energia: ALTO.")
else:
    if consumo == 0:
        print(f"Os dados inseridos para a máquina {maquina} são inválidos.")
