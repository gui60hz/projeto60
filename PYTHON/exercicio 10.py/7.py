produtos = [
    {
        "nome": "laranja",
        "preco": 3
    },
    {
        "nome": "pera",
        "preco": 5
    },
    {
        "nome": "maçã",
        "preco": 4
    },
    {
        "nome": "limão",
        "preco": 2
    },
    {
        "nome": "morango",
        "preco": 10
    },
]

def buscar_produto(produtos, nome):
    encontrado = True
    for i in produtos:
        if i["nome"] == nome:
            print(f"{i["nome"]} = R${i["preco"]:.2f}")
    if not encontrado:
        print("Não encontrado!")

nome = input("Digite um nome: ")

resultado = buscar_produto(produtos, nome)

        