agenda = []

for i in range(3):
    nome = input("Digite seu nome: ")
    telefone = input("Digite o telefone: ")

    contato = {
        "nome": nome,
        "telefone": telefone
    }

    agenda.append(contato)

print("\nAgenda cadastrada:")
for c in agenda:
    print(f"Nome: {c['nome']}, Telefone: {c['telefone']}")