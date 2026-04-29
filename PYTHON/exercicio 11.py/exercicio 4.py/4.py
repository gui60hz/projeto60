import json
import uteis as u

from pathlib import Path

base = Path(__file__).parent
    
listaUsuarios = u.CarregarArquivo()

while True:
    u.menu_inicial()

    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        u.Criar_conta()
    
    elif opcao == 2:
        u.Validar_login()
    
    elif opcao == 3:
        resultado = u.Validar_login()
        if resultado == True:
            u.Acessar_produto()
        else:
            print("Acesso não liberado!")
        
    elif opcao == 4:
        resultado = u.Validar_login()
        if resultado == True:
            u.Cadastrar_produto()
        else:
            print("Acesso não liberado!")
    
    elif opcao == 5:
        resultado = u.Validar_login()
        if resultado == True:
            u.Remover_produto()
        else:
            print("Acesso não liberado!")

    elif opcao == 6:
        print("Encerrando!")
        break