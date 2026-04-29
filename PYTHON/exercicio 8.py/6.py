usuarios = {
    "admin": "1234",
    "joao": "abcd",
    "maria": "senha123"
}

login = input("Digite seu usuário: ")
senha = input("Digite sua senha: ")

if login in usuarios:
    if usuarios[login] == senha:
        print("Acesso permitido!")
    else:
        print("Senha incorreta!")
else:
    print("Usuário não encontrado!")