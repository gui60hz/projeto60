distancia = float(input("Qual a distância da viagem em Km? "))

consumo_carro = float(input("Qual o consumo médio do carro (KM/L)? "))

preco_gasolina = float(input("Qual o preço da gasolina? "))

litros = int((distancia / consumo_carro))

custo = int((litros * preco_gasolina))

print(f"Nessa viagem seu carro irá consumir {litros} litros, e seu gasto será de aproximadamente R${custo} ")