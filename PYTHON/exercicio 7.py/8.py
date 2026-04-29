menu = ["Adicionar Produto", "Ver Carrinho", "Remover Produto", "Encerrar"]
nomes = []
precos = []
carrinho = [{nomes}, {precos}]

print("=== MENU INICIAL ===")

for indice, opcao in enumerate(menu, start=1):
    print(f"{indice}: {opcao}")

opcao_usuario = int(input("Qual opção deseja acessar?"))
    
if opcao_usuario == 1:
        nome =  nomes.append(input("Insira o nome do produto: "))
        preco = precos.append(float(input("Insira o preço: R$")))
elif opcao_usuario == 2:
    print(carrinho)
    soma = 0
    for indice, carrinho in enumerate(nomes, start=1):
        print(f"{indice} - {nomes} - R${precos}")
        somas = soma + precos
        print(f"Preço Total: R${somas}")
elif opcao_usuario == 3:
     carrinho.pop()