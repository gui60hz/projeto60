filmes = [
    {"titulo": "Harry Potter", "genero": "Fantasia"},
    {"titulo": "O Senhor dos Anéis", "genero": "Fantasia"},
    {"titulo": "Panico", "genero": "Terror"},
    {"titulo": "A freira", "genero": "Terror"}
]

pesquisa = input("Digite o nome do filme: ")

encontrado = False

for filme in filmes:
    if filme["titulo"] == pesquisa:
        encontrado = True
        break

if encontrado:
    print("O filme está no catálogo!")
else:
    print("O filme não está no catálogo!")