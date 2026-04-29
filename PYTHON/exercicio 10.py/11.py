convidados = [
    {
        "nome": "joao",
        "status": "Aguardando"
    }
]

def buscar_nome(convidados, busca_nome):
    encontrado = False
    for name in convidados:
        if busca_nome == name["nome"]:
            name["status"] = "Entrou"
            print("Entrou!")
            encontrado = True
            break

    if not encontrado:
        print("Nome não encontrado!")  

def menu():
    print("\n-----MENU-----")
    print("1 - Cadastrar Convidado")
    print("2 - Confirmar Entrada")
    print("3 - Relatório de Presença")
    print("4 - Sair")  
        
while True:
    menu()
    
    opcao = int(input("Digite uma opção: "))

    if opcao == 1:
        nome = input("Digite o nome do convidado: ")
        new_dict = {
            "nome": nome,
            "status": "Aguardando"
        }
        convidados.append(new_dict)
        print("Convidado adicionado com sucesso!")
    
    elif opcao == 2:
        busca_nome = input("Digite o nome: ")
        resultado = buscar_nome(convidados, busca_nome)
    
    elif opcao == 3:
        for i in convidados:
            if i["status"] == "Entrou":
                print(f"Já chegaram: {i['nome']}")
            else:
                print(f"Aguardando: {i['nome']}")

    elif opcao == 4:
        print("Encerrado!")
        break