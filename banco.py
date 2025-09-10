def criar_usuario(usuarios):
    cpf = input("Informe o CPF (somente números): ")
    if cpf in [u["cpf"] for u in usuarios]:
        print("Usuário já cadastrado.")
        return

    nome = input("Informe o nome completo: ")
    nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nº - bairro - cidade/sigla estado): ")

    usuarios.append({"nome": nome, "nascimento": nascimento, "cpf": cpf, "endereco": endereco})
    print("Usuário criado com sucesso!")


def criar_conta(usuarios, contas):
    cpf = input("Informe o CPF do usuário: ")
    usuario = next((u for u in usuarios if u["cpf"] == cpf), None)

    if usuario:
        numero_conta = len(contas) + 1
        contas.append({"agencia": "0001", "numero": numero_conta, "usuario": usuario})
        print("Conta criada com sucesso!")
    else:
        print("Usuário não encontrado.")


def depositar(saldo, valor, extrato):
    if valor > 0:
        saldo += valor
        extrato.append(f"Depósito: R$ {valor:.2f}")
        print("Depósito realizado com sucesso.")
    else:
        print("Valor inválido.")
    return saldo


def sacar(saldo, valor, extrato, limite, saques_realizados, limite_saques):
    if valor > saldo:
        print("Saldo insuficiente.")
    elif valor > limite:
        print("Valor excede o limite por saque.")
    elif saques_realizados >= limite_saques:
        print("Limite diário de saques atingido.")
    elif valor > 0:
        saldo -= valor
        extrato.append(f"Saque: R$ {valor:.2f}")
        saques_realizados += 1
        print("Saque realizado com sucesso.")
    else:
        print("Valor inválido.")
    return saldo, saques_realizados


def exibir_extrato(saldo, extrato):
    print("\n=== EXTRATO ===")
    if extrato:
        for operacao in extrato:
            print(operacao)
    else:
        print("Nenhuma movimentação registrada.")
    print(f"Saldo atual: R$ {saldo:.2f}")
