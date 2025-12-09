import Cliente, Historico, Conta, PessoaFisica, Transacao, ContaCorrente, Deposito, Saque
import textwrap


def criar_cliente(clientes):
    cpf = input("Digite o seu CPF: ")

    if existe_cliente(cpf, clientes):
        print("Cliente ainda não existe")

    nome = input("Digite o seu nome completo: ")
    data_nascimento = input("Informe sua data de nascimento (dd-mm-aaaa)")
    endereco = input("Informe seu endereço: ")

    cliente = PessoaFisica.PessoaFisica(
        nome=nome, data_nascimento=data_nascimento, cpf=cpf, endereco=endereco
    )
    clientes.append(cliente)
    print("Cliente adicionado.")


def existe_cliente(cpf, clientes) -> Cliente:
    for cliente in clientes:
        if cliente.cpf == cpf:
            return cliente
    return None


def encontrar_conta(cliente):
    if not cliente.contas:
        print("Cliente não tem conta.")
        return None
    return cliente.contas[0]  # Retorna qualquer conta que o cliente tiver.


def saque(clientes):
    cpf = input("Digite o seu cpf: ")
    cliente = existe_cliente(cpf=cpf, clientes=clientes)
    if not cliente:
        print("Este cliente não encontrado.")
        return False
    valor: float = float(input("Digite o valor que deseja sacar: "))
    transacao = Saque.Saque(valor)
    conta = encontrar_conta(cliente)

    if not conta:
        return None

    cliente.realizar_transacao(conta, transacao)


def depositar(clientes):
    cpf = input("Digite o cpf: ")
    cliente = existe_cliente(cpf, clientes)

    if not cliente:
        print("Cliente não encontrado!")
        return None

    valor = float(input("Digite o valor do depósito: "))
    transacao = Deposito.Deposito(valor)

    conta = encontrar_conta(cliente)
    if not conta:
        return None

    cliente.realizar_transacao(conta, transacao)


def criar_conta(numero_conta, clientes, contas):
    cpf = input("Informe o CPF do cliente: ")
    cliente = existe_cliente(cpf, clientes)

    if not cliente:
        print("\nCliente não encontrado!")
        return

    conta = ContaCorrente.ContaCorrente.nova_conta(cliente=cliente, numero=numero_conta)
    contas.append(conta)
    cliente.contas.append(conta)

    print("\n=== Conta criada com sucesso! ===")


def listar_contas(contas):

    for conta in contas:
        print("=" * 100)
        print(textwrap.dedent(str(conta)))
        print(conta.saldo)


def exibir_extrato(clientes):
    cpf = input("Digite o CPF: ")
    cliente = existe_cliente(cpf, clientes)

    if not cliente:
        print("Cliente não encontrado!")
        return

    conta = encontrar_conta(cliente)
    if not conta:
        return

    print("\n================ EXTRATO ================")
    transacoes = conta.historico.transacoes

    extrato = ""
    if not transacoes:
        extrato = "Não foram realizadas movimentações."
    else:
        for transacao in transacoes:
            extrato += f"\n{transacao['tipo']}:\n\tR$ {transacao['valor']:.2f}"

    print(extrato)
    print(f"\nSaldo:\n\tR$ {conta.saldo:.2f}")
    print("==========================================")


def menu():
    menu = """
    === Sistema Bancário ===
    [NU] Criar usuário
    [CO] Criar conta
    [D] Depositar
    [S] Sacar
    [L] Listar
    [E] Extrato
    [Q] Sair
   """
    print(menu)
    return input("Escolha uma das opções: ")


if __name__ == "__main__":
    clientes = []
    contas: ContaCorrente = []

    while True:
        opcao = menu()
        if opcao == "NU":
            criar_cliente(clientes=clientes)
        elif opcao == "CO":
            criar_conta(numero_conta, clientes, contas)
            numero_conta = len(contas) + 1
        elif opcao == "D":
            depositar(clientes=clientes)
        elif opcao == "S":
            saque(clientes=clientes)
        elif opcao == "L":
            listar_contas(contas)
        elif opcao == "E":
            exibir_extrato(clientes)
        elif opcao == "Q":
            break
        else:
            print("\nOpção inválida! Tente novamente.")
