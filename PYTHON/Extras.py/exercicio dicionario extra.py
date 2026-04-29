pedidos = {
    1: {
        "cliente": "Rafel",
        "itens": [
            {"nome": "Teclado", "preco": 100.0, "quantidade": 1},
            {"nome": "Mouse", "preco": 50.0, "quantidade": 2}
        ],
        "total": 200.0
    }
}

while True:
    print("\n-----MENU-----")
    print("1 - Criar Pedido")
    print("2 - Listar Pedidos")
    print("3 - Ver detalhes de um pedido")
    print("4 - Atualizar item de um pedido")
    print("5 - Remover item de um pedido")
    print("6 - Deletar pedido")
    print("7 - Sair")

    opcao = int(input("Digite a opção: "))

    if opcao == 1:
        nome_cliente = input("Digite o nome do cliente: ")
        itens = []
        while True:
            nome = input("Digite o nome do produto: ")
            if nome == "":
                break

            preco = float(input("Digite o preço do produto: "))
            quantidade = int(input("Digite a quantidade: "))

            item = {"nome": nome, "preco": preco, "quantidade": quantidade}
            itens.append(item)

            total = 0

            for produto in itens:
                total += produto["preco"] * produto["quantidade"]

            print(f"Total do pedido: R${total:.2f}")

            