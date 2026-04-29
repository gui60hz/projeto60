produtos = [
    {"nome": "bolacha", "preco": 4, "quantidade": 10},
    {"nome": "pão de forma", "preco": 8, "quantidade": 5},
    {"nome": "castanha", "preco": 10, "quantidade": 15}
]

valor_total = 0

for produto in produtos:
    valor_total = produto["preco"] * produto["quantidade"]

print(f"Valor total em estoque: R$ {valor_total}")