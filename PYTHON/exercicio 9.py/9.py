carrinho = [
    {
        "produto": "tomate",
        "preco": 5
    },
    {
        "produto": "batata",
        "preco": 7
    },
    {
        "produto": "limão",
        "preco": 3
    }
]

while True:
    print("\n-----MENU-----")
    print("1 - Adicionar Item")
    print("2 - Remover Item")
    print("3 - Fechar Conta")
    print("4 - Sair")

    opcao = int(input("Digite a opção: "))

    if opcao == 1:
        nome = input("Digite o nome do produto: ")
        preco = int(input("Digite o preço do produto: "))
        new_dict = {"produto": nome, "preco": preco}
        carrinho.append(new_dict)
        print("Produto adicionado com sucesso!")
        print(carrinho)

    elif opcao == 2:
            for indice, item in enumerate(carrinho, start=1):
                print(f"{indice} - {item['produto']} (R${item['preco']})")

            op = int(input("Digite a opção: "))

            if (op - 1) >= 0 and (op - 1) < len(carrinho):
                removido = carrinho.pop(op - 1)
                print(f"{removido['produto']} removido com sucesso!")
            else:
                print("Índice inválido!")
    
    elif opcao == 3:
        soma = 0
        for item in carrinho:
            soma += item["preco"]
        print(f"A valor total é R${soma}")

    elif opcao == 4: 
        break