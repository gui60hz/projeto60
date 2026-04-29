soma = 0
quantidade = 0
 
print("Para somar todos os valores digite: 0")
 
while True:
    numero = int(input("Digite um numero: "))
    if numero == 0:
        break
 
    soma += numero
    quantidade += 1
        
print(f"Quantidade de números digitados: {quantidade}")
print(f"Soma total: {soma}")