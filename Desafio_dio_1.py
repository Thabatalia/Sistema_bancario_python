import textwrap  # para formatação do texto


def menu():
    menu = """\n 
    ====== MENU ======
    [1]\tSacar
    [2]\tDepositar
    [3]\tExtrato
    [4]\tNovo usuário
    [5]\tNova Conta
    [6]\tListar Contas
    [7]\tSair
    Digite a opção desejada:"""
    return input(textwrap.dedent(menu))


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    if valor <= 0:
        return saldo, extrato, numero_saques, False, "@@@ Operação falhou! Valor inválido. @@@"
    if numero_saques >= limite_saques:
        return saldo, extrato, numero_saques, False, "@@@ Operação falhou! Número máximo de saques atingido. @@@"
    if valor > limite:
        return saldo, extrato, numero_saques, False, "@@@ Operação falhou! Valor de saque excede o limite. @@@"
    if valor > saldo:
        return saldo, extrato, numero_saques, False, "@@@ Operação falhou! Saldo insuficiente. @@@"

    saldo -= valor
    extrato += f"Saque:\tR$ {valor:.2f}\n"
    numero_saques += 1
    return saldo, extrato, numero_saques, True, f"Saque de R$ {valor:.2f} realizado com sucesso!"


def depositar(saldo, valor, extrato, /):
    if valor <= 0:
        return saldo, extrato, False, "@@@ Operação falhou! Valor informado inválido. @@@"
    saldo += valor
    extrato += f"Depósito:\tR$ {valor:.2f}\n"
    return saldo, extrato, True, f"Depósito de R$ {valor:.2f} realizado com sucesso!"


def exibir_extrato(saldo, /, *, extrato):
    print("\n ====== Extrato ======")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\n Saldo: \t R$ {saldo:.2f}\n")
    print("============================")


def criar_usuario(usuarios):
    cpf = input("Digite o CPF (somente numeros):")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n @@@ Usuário já cadastrado!@@@")
        return

    nome = input("Digite seu nome completo:")
    data_nascimento = input("Digite sua data de nascimento (dd-mm-aaaa):")
    endereco = input("logradouro,nro - bairro - cidade/sigla estado")

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})


def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None


def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o cpf do usuário (somente numeros):")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n === Conta criada com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}
    print("\n @@@ Usuario não encontrado, processo de criação de conta encerrado @@@")
    return None


def listar_contas(contas):
    for conta in contas:
        linha = f""" \
        Agência:\t {conta['agencia']}
        C/c:\t {conta['numero_conta']}
        Títular:\t {conta['usuario']['nome']}
    """
        print("=" * 100)
        print(textwrap.dedent(linha))


def main():
    AGENCIA = "0001"
    LIMITE_SAQUES = 3
    saldo = 100
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "1":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato, numero_saques, sucesso, mensagem = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
            )
            print("\n" + mensagem)
            if sucesso:
                print(f"Saldo atual: R$ {saldo:.2f}")

        elif opcao == "2":
            valor = float(input("Informe o valor de depósito: "))
            saldo, extrato, sucesso, mensagem = depositar(saldo, valor, extrato)
            print("\n" + mensagem)
            if sucesso:
                print(f"Saldo atual: R$ {saldo:.2f}")

        elif opcao == "3":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "4":
            criar_usuario(usuarios)

        elif opcao == "5":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            if conta:
                contas.append(conta)

        elif opcao == "6":
            listar_contas(contas)

        elif opcao == "7":
            print("\n === Obrigado por usar nosso sistema! ===")
            break

        else:
            print("\n @@@ Opção inválida, tente novamente! @@@")


main()
