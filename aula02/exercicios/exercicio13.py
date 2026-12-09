'''13) Solicite o nome de usuário e a senha. Permita o acesso apenas quando o usuário 
for "admin" e a senha for "1234"
'''

while True: 
    user = input("Digite o nome do usuário: ") 
    senha = input("Digite a senha: ") 
    

    if user == "admin" and senha == "1234": 
            print("Acesso permitido!") 
            break 

    print("Usuário ou senha incorretos!") 