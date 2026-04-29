ranking = [
    {
        "nickname": "Pedrox",
        "pontuacao": 65
    },
    {
        "nickname": "Joaozinho",
        "pontuacao": 80
    },
    {
        "nickname": "Mariazinha",
        "pontuacao": 95
    }
]

while True: 
    print("\n-----MENU-----")
    print("1 - Registrar Recorde")
    print("2 - Ver Líder")
    print("3 - Visualizar Todos")
    print("4 - Sair")
    
    opcao = int(input("Digite a opção que deseja acessar: "))

    if opcao == 1:
        nickname = input("Digite o nickname: ")
        pontuacao = int(input("Digite a pontuação: "))
        encontrado = False

        for nick in ranking:
            if nick["nickname"] == nickname:
                nick["pontuacao"] = pontuacao
                encontrado = True
                print("Recorde Registrado com sucesso!")
        if not encontrado:
                new_dict = {"nickname": nickname, "pontuacao": pontuacao}
                ranking.append(new_dict)
                print("Recorde Registrado com sucesso!")
    elif opcao == 2: 
        lider = ranking[0]
        for nick in ranking:
            if nick["pontuacao"] > lider["pontuacao"]:
                lider = nick
        print(lider)
    elif opcao == 3:
        for nick in ranking:
            print(f"Nickname: {nick['nickname']} | Pontuação: {nick['pontuacao']}")
    elif opcao == 4:
        print("Encerrado!")
        break