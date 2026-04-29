cupons = {
    "DESC10": "10%",
    "PRIMEIRACOMPRA": "5%"
}

cupom_usuario = input("Digite o cupom de desconto: ")

if cupom_usuario in cupons:
    print("Cupom Válido!")
else:
    print("Cupom Inválido!")