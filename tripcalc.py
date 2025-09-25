def main():
    print("CALCULE SUA VIAGEM!!!")
    print("=" * 30)
    # Orçamento
    while True:
        try:
            orçamento = float(input("Qual é o seu orçamento? R$ "))
            if orçamento <= 0:
                print("Orçamento deve ser maior que R$ 0")
                continue
            break 
        except ValueError:
            print("Digite apenas números!")
    print(f"Seu orçamento é de R${orçamento:.2f}")
    print("=" * 30)
    # Pessoas
    while True:
        try:
            pessoas = int(input("Quantas pessoas irão viajar com você? "))
            if pessoas <= 0:
                print(" Número de pessoas deve ser maior que 0!")
                continue
            break
        except ValueError:
            print(" Digite apenas números inteiros!")
    print("=" * 30)
    # Tipo de viagem
    tipo_viagem = {
        "1": "Carro",
        "2": "Avião",
    }  
    print("Opções de viagem:")
    print(f"1  {tipo_viagem['1']}")
    print(f"2  {tipo_viagem['2']}")
    print("=" * 30)
    while True:
        op_viagem = input("Escolha como você vai viajar (1-2): ")
        print("-" * 30)
        if op_viagem in tipo_viagem:
            viagem_escolhida = tipo_viagem[op_viagem]
            print(f"Você vai viajar de {viagem_escolhida}")
            break
        else:
            print("OPÇÃO INVÁLIDA! ESCOLHA UM VALOR ENTRE 1 E 2.")
    print("=" * 30)
    if viagem_escolhida == "Carro":
        print("Autonomia do veículo:")
        print("=" * 30)
        while True:
            try:
                auto = int(input("Qual a autonomia do seu veículo na estrada (Km/l)? "))
                print("=" * 30)
                if auto < 6:
                    print("Autonomia muito baixa")
                    print("=" * 30)
                elif auto > 50:
                    print("Autonomia muito alta")
                    print("=" * 30)
                else:
                    print(f"Autonomia aceita: {auto} Km/L")
                    break
            except ValueError:
                print("ERRO: DIGITE APENAS NÚMEROS\n" + "=" * 30)
        # Distância
        distânciaida = float(input("Qual a distância da IDA Km da sua viagem? ")) 
        distanciatotal = distânciaida * 2
        print(f"Distância ida e volta: {distanciatotal}Km")
        print("=" * 30)
        # Combustível
        preços = {
            "1": 5.90,    # Gasolina Comum
            "2": 6.20,    # Gasolina Aditivada
            "3": 4.40,    # Etanol
            "4": 6.30,    # Diesel
        }
        print("🎯 OPÇÕES DE COMBUSTÍVEL:")
        print(f"1  Gasolina Comum - R$ {preços['1']:.2f}/L")
        print(f"2  Gasolina Aditivada - R$ {preços['2']:.2f}/L")
        print(f"3  Etanol - R$ {preços['3']:.2f}/L")
        print(f"4  Diesel - R$ {preços['4']:.2f}/L")
        print("=" * 30)
        while True:
            opcao = input("Escolha o tipo de combustível (1-4): ") 
            print("-" * 30)
            if opcao in preços:
                preco_litro = preços[opcao]
                print(f"Você escolheu a opção {opcao} - R$ {preco_litro:.2f}/L")
                break
            else:
                print("OPÇÃO INVÁLIDA! ESCOLHA UM VALOR ENTRE 1 E 4.")
        print("=" * 30)
        # Cálculo gasolina
        litros = distanciatotal / auto
        custo_gasolina = litros * preco_litro
        print(f" Custo com gasolina: R$ {custo_gasolina:.2f}")
        print("=" * 30)
    elif viagem_escolhida == "Avião":
        try:
            passagem_avião = float(input("Qual o valor da passagem de avião por pessoa? R$ "))
            total_passagem = passagem_avião * pessoas
            print(f" Você irá gastar um total de R${total_passagem:.2f} com passagens de avião")
        except ValueError:
            print("Digite apenas números!")
    print("=" * 30)
    # Hospedagem 
    tp_hospe = { 
        "1": "Hotel",
        "2": "Casa",                
    }
    print("Opções de hospedagem: ")
    print(f"1 {tp_hospe['1']}")
    print(f"2 {tp_hospe['2']}")
    print("=" * 30)
    while True:
        hopedagem = input("Escolha onde irá hospedar (1-2): ")
        print("-" * 30)
        if hopedagem in tp_hospe:
            hospe_escolhida = tp_hospe[hopedagem]
            print(f"Você irá se hospedar em um {hospe_escolhida}")
            print("=" * 30)
            break
        else:
            print("OPÇÃO INVÁLIDA! ESCOLHA UM VALOR ENTRE 1 E 2")
    custo_alimentacao = 0
    gasto_hospe = 0
    if hopedagem == "1":
        tp_alimentação = {
            "1": "Apenas café da manhã",
            "2": "Apenas almoço",
            "3": "Apenas janta",
            "4": "Café da manhã e almoço",
            "5": "Café da manhã e janta",
            "6": "Almoço e janta",
            "7": "Café da manhã, almoço e janta",
            "8": "Nenhuma das opções"
        }
        print("Opções de alimentação:")
        for i in range(1, 9):
            print(f"{i} {tp_alimentação[str(i)]}")
        while True:
            alimentação = input("Escolha sua alimentação no hotel (1-8): ")
            if alimentação in tp_alimentação:
                alimentação_escolhida = tp_alimentação[alimentação]
                print(f" Sua alimentação no hotel será: {alimentação_escolhida}")
                break
            else:
                print("OPÇÃO INVÁLIDA! ESCOLHA UM VALOR ENTRE 1 E 8")
        if alimentação != "8":  
            while True:
                try:
                    custo_alimentacao_hotel = float(input("Quanto pretende gastar com alimentação extra? R$ "))
                    break
                except ValueError:
                    print("Digite apenas números!")
        while True:
            try:
                dias = int(input("Quantos dias você irá ficar hospedado? "))
                print(f" Você ficará hospedado por {dias} dias")
                break
            except ValueError:
                print("DIGITE APENAS NÚMEROS!")
        while True:
            try:
                valor_diaria = float(input("Qual o valor da diária do hotel por pessoa? R$ "))
                gasto_hospe = pessoas * valor_diaria * dias
                print(f" Você irá gastar R${gasto_hospe:.2f} com hospedagem")
                break
            except ValueError:
                print("DIGITE APENAS NÚMEROS!")
    elif hopedagem == "2":
        while True:
            try:
                custo_alimentacao_casa = float(input("Quanto pretende gastar com alimentação? R$ "))
                break
            except ValueError:
                print("Digite apenas números!")
        while True:
            try:
                aluguel_casa = float(input("Qual o valor do aluguel da casa? R$ "))
                print(f" Você irá gastar R${aluguel_casa:.2f} com aluguel")
                break
            except ValueError:
                print("DIGITE APENAS NÚMEROS!")
    print("=" * 30)
    # Passeios
    valor_passeio = 0  # CORREÇÃO: Inicializar a variável
    while True:
        try:
            numeros_passeio = int(input("Quantos passeios você pretende ir? "))
            if numeros_passeio > 0:
                valor_passeio = float(input("Quanto você pretende gastar com passeios e atividades extras? R$ "))    
            break
        except ValueError:
            print("DIGITE APENAS NÚMEROS!")
    #compras
    print("=" * 30)
    compras_input = input("Quanto você pretende gastar com compras, lembranças e etc...? ")
    compras = float(compras_input.replace(',', '.'))
    print("=" * 30)
    if viagem_escolhida == "Carro" and hospe_escolhida == "Hotel":
        print("Valor total da sua viagem:")
        print(f"Combustível: R${custo_gasolina:.2f}")
        print(f"Hospedagem:  R${gasto_hospe:.2f}")
        print(f"Alimentação: R${custo_alimentacao_hotel:.2f}")
        print(f"Passeios:    R${valor_passeio:.2f}")  # CORREÇÃO: variável correta
        print(f"Compras:     R${compras:.2f}")
        valor_total = custo_gasolina + gasto_hospe + custo_alimentacao_hotel + valor_passeio + compras
        print(f"Sua viagem irá custar no total: R${valor_total:.2f}")
        print(f"Sua viagem irá custar por pessoa: R${valor_total / pessoas:.2f}")
    elif viagem_escolhida == "Carro" and hospe_escolhida == "Casa":
        print("Valor total da sua viagem:")
        print(f"Combustível: R${custo_gasolina:.2f}")
        print(f"Hospedagem:  R${aluguel_casa:.2f}")
        print(f"Alimentação: R${custo_alimentacao_casa:.2f}")
        print(f"Passeios:    R${valor_passeio:.2f}")  # CORREÇÃO: variável correta
        print(f"Compras:     R${compras:.2f}")
        valor_total = custo_gasolina + aluguel_casa + custo_alimentacao_casa + valor_passeio + compras
        print(f"Sua viagem irá custar no total: R${valor_total:.2f}")
        print(f"Sua viagem irá custar por pessoa: R${valor_total / pessoas:.2f}")
    elif viagem_escolhida == "Avião" and hospe_escolhida == "Hotel":
        print("Valor total da sua viagem:")
        print(f"Passagem: R${total_passagem:.2f}")
        print(f"Hospedagem:  R${gasto_hospe:.2f}")
        print(f"Alimentação: R${custo_alimentacao_hotel:.2f}")
        print(f"Passeios:    R${valor_passeio:.2f}")  # CORREÇÃO: variável correta
        print(f"Compras:     R${compras:.2f}")
        valor_total = total_passagem + gasto_hospe + custo_alimentacao_hotel + valor_passeio + compras
        print(f"Sua viagem irá custar no total: R${valor_total:.2f}")
        print(f"Sua viagem irá custar por pessoa: R${valor_total / pessoas:.2f}")
    elif viagem_escolhida == "Avião" and hospe_escolhida == "Casa":
        print("Valor total da sua viagem:")
        print(f"Passagem: R${total_passagem:.2f}")
        print(f"Hospedagem:  R${aluguel_casa:.2f}")
        print(f"Alimentação: R${custo_alimentacao_casa:.2f}")
        print(f"Passeios:    R${valor_passeio:.2f}")  # CORREÇÃO: variável correta
        print(f"Compras:     R${compras:.2f}")  # CORREÇÃO: formatação
        valor_total = total_passagem + aluguel_casa + custo_alimentacao_casa + valor_passeio + compras
        print(f"Sua viagem irá custar no total: R${valor_total:.2f}")
        print(f"Sua viagem irá custar por pessoa: R${valor_total / pessoas:.2f}")
    print("=" * 30)
    print("SUA VIAGEM ESTÁ DENTRO DO ORÇAMENTO!") if valor_total < orçamento else print("ORÇAMENTO EXCEDIDO! PLANEGEM MELHOR SUA VIAGEM")
    print('Lembre-se que isso é apenas uma simulação, os preços podem variar com tempo!')
main()
#UPGRADES: interface com PyQt5 e salvar resultado em arquivo
