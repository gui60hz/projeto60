saldo = 1000
limite_saque = 500
nome_cliente = input("Qual o seu nome? ")

print(f"Olá {nome_cliente}, sejá bem-vindo, seu saldo atual é de R$1.000,00 e seu limite de saque é de R$500,00")

senha_correta = 1234

senha = int(input("Digite sua senha: "))

if senha == senha_correta:
    print("Senha correta, prosseguindo! ")
    saque = float(input("Qual valor deseja sacar? "))
    if saque <= 1000 and saque <= 500:
        if saque > 0 and saque % 10 == 0:
            saldo_restante = saldo - saque
            print(f"Seu saldo atual é de R${saldo_restante} !")
        else:
            print("Saque solicitado é inválido para as notas disponíveis! ")
    else:
        if saque > limite_saque:
            print("Excedeu o limite!")
        elif saque > saldo:
            print("Saldo insuficiente!")
        else:
            print("Tudo certo!")
else:
    print("Senha incorreta!")