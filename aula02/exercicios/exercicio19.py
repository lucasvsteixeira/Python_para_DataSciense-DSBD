# 4) solicitar as notas de 5 alunos e calcular a média da turma.

soma_notas = 0 # variável para armazenar a soma das notas dos alunos

for i in range(5): # loop para solicitar 5 notas dos alunos
    nota = float(input(f"Digite a nota do aluno {i + 1}: ")) # solicita a nota do aluno e converte para float
    soma_notas += nota # adiciona a nota digitada à soma das notas

media = soma_notas / 5 # calcula a média das notas

print(f"A média da turma é: {media:.2f}") # exibe a média da turma