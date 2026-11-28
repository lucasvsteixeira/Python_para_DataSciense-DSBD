while True: # loop infinito que continua até que a senha correta seja digitada
    senha = input("Digite a senha: ") # Solicitação ao usuário que digite a senha e armazena na variável 'senha'

    if senha == "1234": # Verificação se a senha digitada é igual a "1234"
        print("Acesso permitido!") # Exibição de mensagem de acesso permitido se a senha estiver correta
        break # Encerra-se o loop se a senha estiver correta

    print("Senha incorreta!") # Exibe-se a mensagem de senha incorreta se a senha digita não for igual a "1234"

    