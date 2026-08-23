MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0.0
}

def report():   # Retorna o valor associado à cada recurso.
    print("Current resources:")
    for i in resources: # Como não tem a unidade dentro do dicionário, aqui eu estou adicionando à mão.
        if i == "coffee":
            print(f"{i}: {resources[i]}g")
        elif i == "money":
            print(f"{i}: ${resources[i]}")
        else:
            print(f"{i}: {resources[i]}ml")


def choice():   # Implemento a escolha do usuário, se ele quer um café, se quer desligar a máquina ou se quer ver o relatório.
    while True:
        drink = input("What would you like? (espresso/latte/cappuccino): ").lower()
        if drink == "report":
            report()    # Caso ele queira ver o relatório.
        elif drink == "off":
            print("Turning off the coffee machine.")
            return False    # Caso ele queira desligar, simplesmente retorno False, que vai quebrar o loop da função coffee_machine().
        elif drink in MENU:
            return drink


def check_resources(drink): # Verifica se a máquina tem recursos suficientes para fazer o café escolhido.
    for ingredient in MENU[drink]["ingredients"]:   # Acesso o ingrediente escolhido.
        if resources[ingredient] < MENU[drink]["ingredients"][ingredient]:
            # resources[ingredient] já olha o valor associado à cada ingrediente, uma vez que o dicionário possui apenas o nome do ingrediente como chave.

            # MENU[drink]["ingredients"][ingredient], dentro do dicionário MENU temos os diferentes tipos de café, dentro de cada tipo de café temos
            # os ingredientes necessários para fazer aquele tipo de café, e dentro de cada ingrediente temos a quantidade necessária para fazer aquele tipo de café.
            # além disso, o dicionário MENU também possui o custo de cada tipo de café.
            print(f"Sorry, there is not enough {ingredient}.")
            return False
    return True


def process_coins(cost):
    print("Please insert coins.")
    total = 0
    # De forma a simplificar o problema, vamos aceitar apenas moedas.
    # Dessa maneira, vamos criar um dicionário com o nome e o valor de cada moeda.
    coins = {
        "quarters": 0.25,
        "dimes": 0.10,
        "nickels": 0.05,
        "pennies": 0.01,
    }

    for coin, value in coins.items():   # coins.items() retorna o nome e o valor da moeda, que são armazenados nas variáveis coin e value, respectivamente.
        total += int(input(f"How many {coin}?: ")) * value
        # Aqui, o usuário insere a quantidade de cada moeda, que é multiplicada pelo valor da moeda e somada ao total.
        if total >= cost:
            return total

    return total
    
def make_coffee(drink):
    for ingredient in MENU[drink]["ingredients"]:   # Verifico so ingredientes necessários para fazer o café escolhido.
        resources[ingredient] -= MENU[drink]["ingredients"][ingredient] # Atualizo os recursos da máquina.
    resources["money"] += MENU[drink]["cost"]   # Atualizo o dinheiro da máquina.
    print(f"Here is your {drink}. Enjoy!")

def coffee_machine():
    while True:
        drink = choice()    # O report está dentro dessa função, então não precisa ser chamado aqui.
        if not drink:
            break   # Se não for uma opção dentro do dicionário MENU, a função choice() retorna False, que quebra o loop da função coffee_machine().
        if check_resources(drink):  # Verifico se a máquina tem recursos suficientes para fazer o café escolhido.
            payment = process_coins(MENU[drink]["cost"])    # Solicito o pagamento associado ao café escolido.
            # MENU[drink]["cost"] acessa o custo do café que foi escolhido e armazenado em drink.
            if payment >= MENU[drink]["cost"]:  # Caso o pagamento seja maior, o usuário recebe o troco e a máquina faz o café.
                change = round(payment - MENU[drink]["cost"], 2)
                if change > 0:
                    print(f"Here is ${change} in change.")
                make_coffee(drink)
            else:
                print(f"Srry, that's not enough money, ${payment} refunded.")

coffee_machine()