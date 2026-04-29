soma = 0

print("Para verificar o total arrecadado digite: 0")
while True:
    numero = float(input("Diigte o valor: "))
    if numero == 0:
        break

    soma += numero

print(f"O total arrecadado foi de: R${soma} ")