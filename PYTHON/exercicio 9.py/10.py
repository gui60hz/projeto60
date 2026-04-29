produtos = [
        {
            "id": "1",
            "nome": "pizza",
            "preco": 50
        },
        {
            "id": "2",
            "nome": "lanche",
            "preco": 30
        },
        {
            "id": "3",
            "nome": "refrigerante",
            "preco": 10
        }
    ]

while True:
    print("\n-----MENU-----")
    print("1 - Adicionar Produto")
    print("2 - Consultar ID")
    print("3 - Relatório Geral")
    print("4 - Sair")

    opcao = int(input("Digite a opção: "))

    if opcao == 1:
        while True:
            new_id = (input("Digite o id do produto: "))
            for i in produtos:
                if new_id == i["id"]:
                    print("Inválido")
                    break
                    
            else:
                new_nome = input("Digite o nome do produto: ")
                new_preco = int(input("Digite o preço do produto: "))
                new_dict = {
                    "id": new_id,
                    "nome": new_nome,
                    "preco": new_preco
                    }
                produtos.append(new_dict)
                break
    
    elif opcao == 2:
        busca_id = input("Digite o id: ")
        encontrado = False

        for i in produtos:
            if busca_id == i["id"]:
                print(f"ID: {i['id']}")
                print(f"Nome: {i['nome']}")
                print(f"Preço: R$ {i['preco']}")
                encontrado = True
                break

        if not encontrado:
            print("Produto não encontrado.")

    elif opcao == 3:
        print("\nRELATÓRIO GERAL DE PRODUTOS")
        print("-" * 40)
        print(f"{'ID':<5}{'Nome':<20}{'Preço':<10}")
        print("-" * 40)

        for produto in produtos:
            print(f"{produto['id']:<5}{produto['nome']:<20}R$ {produto['preco']:<10}")

        print("-" * 40)
        
    elif opcao == 4:
        print("Encerrado!")
        break    
