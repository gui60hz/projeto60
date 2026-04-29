from pathlib import Path

base = Path(__file__).parent
with open(base / "teste.txt", "r", encoding="utf-8") as f:
    conteudo = f.read()

print(f"O conteúdo atual do arquivo é: \n{conteudo}")

adicionar_texto = input("Digite o texto que deseja gravar: ")

with open(base / "teste.txt", "a", encoding="utf-8") as f:
    f.write("\n" + adicionar_texto)

with open(base / "teste.txt", "r", encoding="utf-8") as f:
    conteudo = f.read()

print(f"O novo conteúdo do arquivo é: \n{conteudo}")