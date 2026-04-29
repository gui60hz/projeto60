acervo = [
    {
        "nome" : "Memorias Postumas de Bras Cubas",
        "autor" : "Machado de Assis"
     },
     {
        "nome": "Dom Quixote",
        "autor": "Miguel Cervantes"
     },
     {
        "nome": "Dom Casmurro",
        "autor": "Machado de Assis"

     }
]

for livro in acervo:
    print(f"O livro {livro["nome"]} foi escrito por {livro["autor"]}")