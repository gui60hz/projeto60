convidados = []

contador = 0

while contador < 3:
    nome = input("Qual nome deseja adicionar? ")
    convidados.append(nome)
    contador = contador + 1

convidados.insert(0, "Silvio Santos")

print(convidados)

convidados.remove(input("Qual nome deseja retirar? "))

print("Quantidade de convidados:", len(convidados))