funcionarios = [{"nome": "João", "salario": 5500},
    {"nome": "Eduardo", "salario": 3000},
    {"nome": "Rafael","salario": 4000}
]

for funcionario in funcionarios:
    if funcionario["salario"] > 5000:
        print(funcionario["nome"])
