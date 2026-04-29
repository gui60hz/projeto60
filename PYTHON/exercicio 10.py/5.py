lista_notas = []

def calcular_media(lista_notas):
    return sum(lista_notas) / len(lista_notas)

for i in range(3):
    nota = float(input("Digite uma nota: "))
    lista_notas.append(nota)

resultado = calcular_media(lista_notas)

print(resultado)