tarefas = [{"tarefa": "Estudar python", "descricao": "Estudar no Senac","status": "Pendente"},
           {"tarefa": "Fazer exercícios de python", "descricao": "Fazer lista 09", "status": "Pendente"},
           {"tarefa": "Revisar conteúdo", "descricao": "Revisar teoria e exercícios", "status": "Pendente"}
]

while True:
    print("\n-----MENU-----")
    print("1 - Adicionar Tarefa")
    print("2 - Visualizar Lista")
    print("3 - Concluir Tarefa")
    print("4 - Sair")

    opcao = int(input("Digite a opção: "))

    if opcao == 1:
        add_tarefa = input("Digite a tarefa deseja adicionar: ")
        desc_tarefa = input("Digite a descricão da nova tarefa: ")
        new_dict = {"tarefa": add_tarefa,"descricao": desc_tarefa, "status": "Pendente"}
        tarefas.append(new_dict)
        print(tarefas)
    elif opcao == 2:
        for tarefa in tarefas:
            print(f"{tarefa["tarefa"]} - {tarefa["status"]}")
    elif opcao == 3:
        conclusao = input("Digite a tarefa deseja concluir: ")
        encontrada = False

        for tarefa in tarefas:
            if tarefa["tarefa"] == conclusao:
                tarefa["status"] = "Concluido"
                encontrada = True
                print("Tarefa concluída!")
                print(tarefa)
        if not encontrada:
            print("Tarefa não encontrada!")
    elif opcao == 4:
        break