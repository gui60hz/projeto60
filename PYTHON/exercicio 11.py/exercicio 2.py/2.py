from pathlib import Path

base = Path(__file__).parent
with open(base / "teste.txt", "r", encoding="utf-8") as f:
    conteudo = f.read()

print(conteudo)