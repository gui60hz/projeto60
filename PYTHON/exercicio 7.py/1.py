convidados = ["Joao", "Maria", "Carlos", "Alberto", "Rodolfo"]

nome = input("Qual nome deseja pesquisar na lista de convidados? ")

if nome in convidados:
    print(" O nome está na lista de convidados! ")
else:
    print("O nome não está na lista de convidados! ")