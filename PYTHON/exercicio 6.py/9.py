import random
numero_secreto = random.randint(1, 10)
 
for i in range(1,11):
    adivinha = int(input("Digite um número entre 1 e 10: "))
    if adivinha < numero_secreto:
        print("Dica: Maior")
    elif adivinha > numero_secreto:
        print("Dica: Menor")
    else:
        print(f"Você acertou! Número secreto é: {numero_secreto}")
        break