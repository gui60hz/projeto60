notas_alunos = [
    {
        "nome": "Maria",
        "nota": [8, 5, 6]
    },
    {
        "nome": "João",
        "nota": [10, 7.5, 4]
    },
    {
        "nome": "Carlos",
        "nota": [9.5, 5.5, 7.5]
    },
    {
        "nome": "Paulo",
        "nota": [8.9, 3.5, 6]
    },
    {
        "nome": "Gabrielly",
        "nota": [10, 9, 8.5]
    }
]

def gerar_relatorio(notas_alunos, opcao):
    if opcao == 1:
        print("Médias dos alunos:")
        for i in notas_alunos:
            media = sum(i["nota"]) / len(i["nota"])
            print(f"{i['nome']}: {media:.2f}")

    elif opcao == 2:
        print("Alunos aprovados:")
        for i in notas_alunos:
            media = sum(i["nota"]) / len(i["nota"])
            if media >= 7:
                print(i["nome"])

print("1 - Média individual")
print("2 - Alunos aprovados")

opcao = int(input("Digite a opção desejada: "))

gerar_relatorio(notas_alunos, opcao)