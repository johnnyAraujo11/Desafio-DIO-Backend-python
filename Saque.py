import Conta
import Transacao


class Saque(Transacao.Transacao):

    def __init__(self, valor: float):
        self._valor: float = valor

    @property
    def valor(self) -> float:
        return self._valor

    def registrar(self, conta: Conta):
        sucesso_saque = conta.sacar(self.valor)

        if sucesso_saque:
            conta.historico.adicionar_transacao(
                self
            )  # Adiciona a instância da própria classe na lista de transações
