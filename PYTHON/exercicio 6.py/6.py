contador = 0
soma = 0

while contador < 5:
    n = int(input(f"Digite o {contador + 1}° número: "))
    soma += n
    contador += 1

print(f"A soma dos 5 números é: {soma}")

