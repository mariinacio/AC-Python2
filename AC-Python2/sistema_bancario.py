saldo = 0.0
extrato = []

# criei essa função para conseguir adicionar dinheiro no saldo
def adicionar_dinheiro(saldo):
    valor = float(input("Digite o valor do depósito: R$ "))
    
    # verificando se o valor é maior que 0
    if valor > 0:
        saldo += valor
        extrato.append(f"Depósito: R$ {valor:.2f}")  # guardo no extrato
        print("Depósito realizado com sucesso!")
    else:
        print("Valor inválido.")
    
    return saldo


# criei essa função para sacar dinheiro do saldo
def sacar_dinheiro(saldo):
    valor = float(input("Digite o valor do saque: R$ "))
    
    # vejo se o valor é válido
    if valor <= 0:
        print("Valor inválido.")
    
    # vejo se tem saldo suficiente
    elif valor > saldo:
        print("Saldo insuficiente.")
    
    # se tiver, faz o saque
    else:
        saldo -= valor
        extrato.append(f"Saque: R$ {valor:.2f}") 
        print("Saque realizado com sucesso!")
    
    return saldo


# mostrar tudo que aconteceu na conta
def mostrar_extrato(saldo):
    print("\n===== EXTRATO =====")
    
    if len(extrato) == 0:
        print("Não foram realizadas movimentações.")
    
    else:
        for item in extrato:
            print(item)
    
    print(f"Saldo atual: R$ {saldo:.2f}")


opcao = ""

# fiz esse while para o menu ficar repetindo até o usuário sair, como voce solicitou citó 
# (tive um poco de dificuldade para conseguir linkar as funções, mas consegui)
while opcao != "4":
    print("\n===== MENU DO BANCO =====")
    print("1 - Adicionar Dinheiro")
    print("2 - Sacar Dinheiro")
    print("3 - Mostrar Extrato")
    print("4 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    # chama a função de depósito
    if opcao == "1":
        saldo = adicionar_dinheiro(saldo)
    
    # chama a função de saque
    elif opcao == "2":
        saldo = sacar_dinheiro(saldo)
    
    # aqui mostra o extrato
    elif opcao == "3":
        mostrar_extrato(saldo)
    
    elif opcao == "4":
        print("Saindo do sistema...")
    
    else:
        print("Opção inválida, tenta de novo")