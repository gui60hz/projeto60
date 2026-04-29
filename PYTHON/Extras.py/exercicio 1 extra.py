def validar_dados(nota, salario, tempo):
    if nota < 0 or nota > 10:
        return False
    if salario <= 0:
        return False
    if tempo < 0:
        return False
    return True

def classificar_funcionario(nota, tempo, salario):
    if nota >= 9 and tempo >= 5 and salario < 5000:
        return "Funcionário Destaque", 0.20
    elif nota >= 7 and tempo >= 2:
        return "Funcionário Bom", 0.10
    elif nota >= 5:
        return "Funcionário Regular", 0.05
    else:
        return "Funcionário em Avaliação", 0
    
def aumento_salario(salario, percentual):
    return salario + (salario * percentual)

def dados():
    nome = input("Qual o nome do funcionário? ")
    nota = float(input("Qual a nota do funcionário? "))
    tempo = int(input("Qual o tempo de empresa em anos? "))
    salario = float(input("Qual o salário do funcionário? "))

    if not validar_dados(nota, tempo, salario):
        print("Dados inválidos!")
        return
    
    classificacao, percentual = classificar_funcionario(nota, tempo, salario)
    novo_salario = aumento_salario(salario, percentual)

    print(F"Funcionário: {nome}")
    print(f"Classificação: {classificacao}")

    if percentual > 0:
        print(f"Novo salário: {novo_salario}")
    else:
        print("Novo salário: Não recebe aumento")

dados()