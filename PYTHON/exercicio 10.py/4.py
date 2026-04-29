def conversor_moedas(real, cambio):
    return real * cambio

real = float(input("Digite o valor em R$: "))
cambio = float(input("Digite o valor da taxa: "))

resultado = conversor_moedas(real, cambio)

print(f"O resultado da conversão é : {resultado}")