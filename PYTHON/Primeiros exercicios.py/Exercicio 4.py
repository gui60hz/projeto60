velocidade = int(input("Insira a velocidade do veiculo: "))

excesso = (velocidade - 80)

multa = excesso * 7

if velocidade > 80:
    print(f"Você ultrapassou {excesso} km/h acima do limite da via! A multa vai custar R${multa}")

else:
    print("Boa viagem! Dirija com segurança!")