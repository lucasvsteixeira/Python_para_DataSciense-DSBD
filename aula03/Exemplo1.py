# Inicializar a variável soma com o valor 0

soma = 0

for i in range(5):
    # Solicitar ao usuário que digite a temperatura
    temperatura = float(input(f'Temperatura {i+1}: '))
    soma += temperatura
    # soma = soma + temperatura
# calcular a média das temperaturas
media = soma/5

# Exibir a média da temperatura com duas casas decimais
print(f'Temperatura média: {media:.2f} °C')