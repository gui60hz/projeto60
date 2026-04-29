clima = [
    {
        "dia": "26/03/2026", "temp_max": 35, "temp_min": 22
    },
    {
        "dia": "27/03/2026", "temp_max": 32, "temp_min": 19
    },
    {
        "dia": "28/03/2026", "temp_max": 28, "temp_min": 15
    }
]

while True:
    print("\n-----MENU-----")
    print("1 - Registrar Dia")
    print("2 - Relatório de Variação")
    print("3 - Sair")

    opcao = int(input("Digite a opção: "))

    if opcao == 1:
        new_dia = input("Digite uma data(DIA/MÊS/ANO): ")
        tempe_max = int(input("Digite a temperatura máxima: "))
        tempe_min = int(input("Digite a temperatura mínima: "))
        new_dict = {"dia": new_dia, "temp_max": tempe_max, "temp_min": tempe_min}
        clima.append(new_dict)

    elif opcao == 2:
        for temp in clima:
            print(f"Dia: {temp['dia']} | Temperatura Máxima: {temp['temp_max']}°C | Temperatura Mínima: {temp['temp_min']}°C")
    
    elif opcao == 3:
        print("Encerrado!")
        break