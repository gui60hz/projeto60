import json
from pathlib import Path

base = Path(__file__).parent

def menu_inicial():
    print("-----MENU-----")
    print("1 - Criar uma conta")
    print("2 - Realizar Login")
    print("3 - Acessar produtos")
    print("4 - Adicionar produto")
    print("5 - Remover produto")
    print("6 - Sair")

def CarregarArquivo():
    with open(base / "usuarios.json","r",encoding="utf-8") as f:
        conteudo  = json.load(f)
        return conteudo
    
def Criar_conta():
        listaUsuarios = CarregarArquivo()
        user = input("Digite o usuário: ")
        senha = input("Digite uma senha: ")
        new_dict = {
            "id": len(listaUsuarios) + 1,
            "usuario": user,
            "senha": senha
        }
        listaUsuarios.append(new_dict)
        with open(base / "usuarios.json", "w", encoding="utf-8") as arq:
            json.dump(listaUsuarios, arq, indent=2)

def Acessar_produto():
    with open(base / "produtos.json", "r", encoding="utf-8") as f:
          conteudo = json.load(f)
    for i in conteudo:
         print(f"{i["id"]} - {i["nome"]}")

    opcao = int(input("Digite a opção desejada: "))

    for i in conteudo:
        if opcao == i["id"]:
             print(f"{i["nome"]} = R${i["preco"]:.2f}")

def Validar_login():
    usuario_login = input("Digite o usuário: ")
    senha_login = input("Digite a senha: ")
    with open(base / "usuarios.json", "r") as f:
        conteudo = json.load(f)

    login_sucesso = False

    for i in conteudo:
        if usuario_login == i["usuario"] and senha_login == i["senha"]:
            print("Login bem-sucedido!")
            return True

    if not login_sucesso:
            print("Usuário ou senha incorretos.")

def Cadastrar_produto():
    with open(base / "produtos.json", "r", encoding="utf-8") as f:
         conteudo = json.load(f)
    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço: "))
    new_dict = {
        "id": len(conteudo) + 1,
        "nome": nome,
        "preco": preco
    }
    conteudo.append(new_dict)
    with open(base / "produtos.json", "w", encoding="utf-8") as arq:
        json.dump(conteudo, arq, indent=2)

def Remover_produto():
    conteudo = Carregar_arquivo("produtos.json")
    for i in conteudo:
         print(f"{i["id"]} - {i["nome"]}")

    remove_produto = int(input("Digite a opção que deseja remover: "))
    print(conteudo)

    for i in conteudo:
        if remove_produto == i["id"]:
            conteudo.pop(remove_produto - 1)

    status = Salvar_arquivo("produtos.json", conteudo)
    if status:
        print("Removido com sucesso!")
    else:
        print("Deu erro!")

def Carregar_arquivo(nome_do_arquivo):
     with open(base / nome_do_arquivo, "r", encoding="utf-8") as f:
          return json.load(f)


def Salvar_arquivo(nome_do_arquivo, informacao):
     with open(base / nome_do_arquivo, "w", encoding="utf-8") as f:
          json.dump(informacao, f)
          return True