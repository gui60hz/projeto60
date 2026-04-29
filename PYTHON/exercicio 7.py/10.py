compras = ["Arroz", "Gelo", "Pamonha"]

print("--- SEU CARRINHO ---")
for indice, produto in enumerate(compras, start=1):
    print(f"{indice} - {produto}")