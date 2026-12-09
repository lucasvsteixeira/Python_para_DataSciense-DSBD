'''2) Um sistema monitora a temperatura e a vibração de uma máquina industrial.
Criar um programa para permitir que o usuário digite a temperatura e o sistema emita 
um alerta quandoa temperatura ultrapassar 80 °C ou a vibração ultrapassar 15 mm/s.
'''
lim_temp = 80.0
lim_vibr = 15.0

temperatura = float(input("Digite a temperatura (°C) da máquina: "))
vibracao = float(input("Digite a vibração (mm/s) da máquina: "))

if temperatura > lim_temp or vibracao > lim_vibr:
    print("ALERTA! A máquina está em estado crítico! Verifique imediatamente!")
    if temperatura > lim_temp:
        print(f"A temperatura da máquina está acima do limite de {lim_temp}°C.")
    if vibracao > lim_vibr:
        print(f"A vibração da máquina está acima do limite de {lim_vibr} mm/s.")
else:
    print("Status normal: a máquina está operando dentro dos limites normais.")