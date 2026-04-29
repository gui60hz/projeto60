historico_senhas = ["1234", "senha123", "admin"]

nova_senha = input("Digite a nova senha: ")

if nova_senha in historico_senhas:
    print("ERRO: Você já usou essa senha recentemente!")
else:
    historico_senhas.append(nova_senha)
    historico_senhas.pop(0)