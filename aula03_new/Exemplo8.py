# Exemplo: Desempacotando uma tupla
produto = (101, "Notebook", 3500.00) # Cria-se a tupla denominada 'produto' com três elementos: um inteiro, uma string e um float

codigo, nome, preco = produto # Desempacota a tupla em três variáveis: codigo, nome e preco

print(f'Código: {codigo}') # Exibe o valor da variável codigo no terminal
print(f'Produto: {nome}') # Exibe o valor da variável nome no terminal
print(f'Preço: R${preco:.2f}') # Exibe o valor da variável preco no terminal com duas casas decimais