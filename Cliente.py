import Conta, Transacao


class Cliente:
    def __init__(self, endereco: str):
        self.endereco: str = endereco
        self.contas: list[Conta] = []

    def realizar_transacao(self, conta: Conta, transacao: Transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta: Conta):
        self.contas.append(conta)
