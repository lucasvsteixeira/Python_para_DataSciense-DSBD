'''11) Uma indústria utiliza sensores para monitorar a temperatura de suas 
máquinas. Desenvolva um programa que solicite o nome da máquina e sua 
temperatura atual em graus Celsius'''

maquina = input("Informe o nome da máquina: ").strip()

while True:
    entrada_temp = input("Digite a temperatura (°C) atual da máquina: ").strip().replace(",", ".")
    try:
        temperatura = float(entrada_temp)
        break
    except ValueError:
        print("Erro: Por favor, digite um valor numérico válido para a temperatura (ex.: 45.5 ou 45,5).")

if temperatura < 40:
    desempenho = "Operação normal!"
    nivel = "NORMAL"
elif temperatura < 60:
    desempenho = "Atenção!"
    nivel = "ATENÇÃO"
elif temperatura < 80:
    desempenho = "Alerta de Aquecimento!"
    nivel = "ALERTA"
else:
    desempenho = "ALERTA! Verificar imediatamente a temperatura da máquina!"
    nivel = "CRÍTICO"

print(f"[{nivel}] | A máquina {maquina} está com a temperatura de {temperatura:.2f}°C.")
print(f"Mensagem: {desempenho}")
