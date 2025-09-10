from banco import criar_usuario, criar_conta, depositar, sacar, exibir_extrato

usuarios = []
contas = []
saldo = 0
extrato = []
limite = 500
saques_realizados = 0
limite_saques = 3

while True:
    opcao = input("\n[d] Depositar | [s] Sacar | [e] Extrato | [nu] Novo Usuário | [nc] Nova Conta | [q] Sair\n=> ")

    if opcao == "d":
        valor = float(input("Valor do depósito: "))
        saldo = depositar(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Valor do saque: "))
        saldo, saques_realizados = sacar(saldo, valor, extrato, limite, saques_realizados, limite_saques)

    elif opcao == "e":
        exibir_extrato(saldo, extrato)

    elif opcao == "nu":
        criar_usuario(usuarios)

    elif opcao == "nc":
        criar_conta(usuarios, contas)

    elif opcao == "q":
        break

    else:
        print("Opção inválida.")
