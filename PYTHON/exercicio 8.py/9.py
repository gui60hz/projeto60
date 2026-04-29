cardapio = { 
    "X-Tudo": 40,
    "X-Bagunça": 30,
    "X-Salada": 22,
    "X-Bacon": 25,
    "X-Egg": 23
}

while True:
    print("1 - Ver Cardápio Completo")
    print("2 - Consultar Preço Específico")
    print("3 - Sair")

    opcao = int(input("Qual opção deseja acessar: "))

    if opcao == 1:
        for chave,valor in cardapio.items():
            print(f"{chave}: R${valor}")
        input("Aperte enter para voltar")
    elif opcao == 2:
        print("1 - X-Tudo")
        print("2 - X-Bagunça")
        print("3 - X-Salada")
        print("4 - X-Bacon")
        print("5 - X-Egg")

        escolha_op2 = input("Qual lanche deseja verificar o valor? ")
        if escolha_op2 in cardapio:
            print(cardapio[escolha_op2])
    elif opcao == 3:
        print("Encerrando!")
        break