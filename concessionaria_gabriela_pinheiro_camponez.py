cliente = {
    "nome": input("Qual seu nome: "),
    "telefone": input("Seu telefone: "),
    "saldo": float(input("Digite seu saldo inicial: "))
}
carros = [{"marca": "volkswagen" ,"modelo": "gol"},
          {"marca": "fiat","modelo":"argo"},
          {"marca": "toyota","modelo": "corola"},
          {"marca": "ford","modelo": "ka"},
          {"marca": "honda","modelo": "civic"}]

preco_carros = {
    "volkswagen" : 83038.0,
    "toyota" : 93980.0,
    "fiat" : 165890.0,
    "ford" : 48794.0,
    "honda" : 24225.0
}
carros_aluguel = [
    ("honda","civic"),
    ("fiat","argo")
]
carros_venda = [
    ("toyota","corola"),
    ("volkswagen","gol"),
    ("ford","ka")
]
def menu():
    print("\n---Concessionaria Gabriela---\n")
    print("1 - Vender carro")
    print("2 - Alugar carro")
    print("3 - Comprar carro")
    print("4 - Ver saldo")
    print("5 - Sair")

def vender_carros():
    print("\nVenda de carros")
    
    marca = input("Digite a marca do carro: ").lower()
    modelo = input("Digite o modelo do carro: ").lower()
    
    
    if not carros :
        print("Não tem esse carrro na lista de referencia.")
        return
    
    valor = preco_carros[marca]    
    proposta = valor*0.12
    cliente["saldo"] += proposta

    print(f"valor original :{valor}")
    print(f"Proposta de compra: {proposta}")

    pergunta = input("Deseja vender o carro? (sim ou nao)? ")

    if  pergunta == "sim" :
       print("carro vendido.")
    else:
        print("cancelado.")

def alugarcarros ():
    print("\nAluguel de carro")

    if not carros_aluguel:
        print("Não tem o carro")
        return
    
    print("\nCarros disponiveis ")
    for i, carro in enumerate(carros_aluguel):
        print(f"{i+1} - {carro[0]} ({carro[1]})")

    escolha = int(input("escolha o numero do carro: "))-1

    if escolha < 0 or escolha >= len(carros_aluguel):
        print("opacao invalida")
        return 
    dias = int(input("quantos dias quer alugar?"))
    valorT = dias * 77

    print(f"valor do total aluguel: {valorT:.2f}")

    if cliente["saldo"] < valorT:
        print("sem saldo")
        return
    
    confirmacao = input("confirmar aluguel (Sim/nao)")
    if confirmacao == "sim":
        cliente["saldo"] -= valorT

        carro = carros_aluguel.pop(escolha)
        print(f"Voce escolheu alugar '{carro[0]}'.")
    else:
        print("cancelado")

def comprarcarros():
    print("compra de carros")

    if not carros_venda:
        print("Nao tem carros disponivel.")
        return
    print("\ncarros a venda:")
    for i, carro in enumerate(carros_venda):
        print(f"{i + 1} - {carro[0]} ({carro[1]})")

    escolha = int(input("escolha o carro: ")) -1

    if escolha <0 or escolha >= len(carros_venda):
        print("invalida")
        return
    
    marca= carros_venda[escolha][0]
    valorP = preco_carros[marca]
    valorF = valorP * 0.25

    print(f"valor do carro: {valorF:.2f}")

    if cliente["saldo"] < valorF:
        print("saldo negativo")
        return
    
    confirmacao = input("confirmar compra (Sim/nao)")
    if confirmacao == "sim":
        cliente["saldo"] -= valorF

        carro = carros_venda.pop(escolha)

        print(f"comprou o {carro[0]}.")
    else:
        print("cancelado")

while True:
    menu()

    opcao=input("Escolha uma opção:")

    match opcao:
        case "1":
            vender_carros()
        case "2":
            alugarcarros()
        case "3":
            comprarcarros()
        case "4":
            print(f"Saldo atual: {cliente['saldo']:.2f}")
        case "5":
            print("fim")
            break
        case _:
            print("opcao invalida.")