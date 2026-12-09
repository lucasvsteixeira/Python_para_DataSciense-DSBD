lim_temp = 35.0
lim_umidade = 0.3

temperatura = float(input("Digite a temperatura do ambiente industrial (°C): "))
umidade = float(input("Digite o percentual de umidade do ambiente industrial (%): "))

umidade_decimal = umidade / 100.0


if temperatura > lim_temp and umidade_decimal < lim_umidade:
    print("ALERTA! Temperatura acima de 35°C e umidade abaixo do limite de 30%!")
else:
    print("Status NORMAL: a temperatura e a umidade estão dentro dos limites esperados.")