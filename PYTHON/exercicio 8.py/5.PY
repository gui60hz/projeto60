vendas = {
    "Eletrônicos": 10000,
    "Roupas": 2000,
    "Alimentos": 3000
}

for chave, valor in vendas.items():
    print(f"Categoria: {chave} - Total vendido: R${valor}")