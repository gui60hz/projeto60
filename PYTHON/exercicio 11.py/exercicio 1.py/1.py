texto = input("Digite um texto: ")

with open("texto.txt", "w") as f:
    f.write(texto)