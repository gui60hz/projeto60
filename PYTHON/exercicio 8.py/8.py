notas = {"materia": "Matematica", "p1": 8, "p2": 7, "p3": 10.5}

media = 0

for i, valor in notas.items():
    if isinstance(valor, int) or isinstance(valor, float):
        media +=  valor

print(f"A média é: {media / 3}")