numeros = [10, 5, 22, 8, 31, 4]

pares = []
impares = []

for item in numeros:
    if item % 2 == 0:
        pares.append(item)
    else:
        impares.append(item)

print("Lista de números:",numeros)

print("Números pares:", pares)
print("Números ímpares:", impares)