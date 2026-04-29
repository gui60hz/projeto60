estoque = {
    "Maçã": 10,
    "Pera": 5,
    "Abacaxi": 3
}

fruta = input("Digite a Fruta: ")

if fruta in estoque:
    if estoque[fruta] > 0:
        estoque[fruta] -= 1
        print(f"Venda realizada! Novo estoque de {fruta}: {estoque[fruta]}")
    else:
        print(f"{fruta} está esgotada.")
else:
    print(f"{fruta} não está disponível no estoque.")