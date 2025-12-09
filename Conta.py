import Cliente, Historico, Conta


class Conta:
    def __init__(self, cliente, numero):
        self._saldo: float = 0
        self._numero: int = numero
        self._agencia: str = "0020"
        self._cliente: Cliente = cliente
        self._historico = Historico.Historico()

    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int) -> Conta:
        return cls(cliente, numero)

    @property
    def saldo(self) -> float:
        return self._saldo

    @property
    def numero(self) -> int:
        return self._numero

    @property
    def agencia(self) -> str:
        return self._agencia

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def historico(self) -> Historico:
        return self._historico

    def sacar(self, valor: float) -> bool:
        saldo = self.saldo
        if saldo > valor:
            self._saldo -= valor
            print("Saldo realizado com sucesso!")
            return True
        else:
            print("Saldo insuficiente.")
            return False

    def depositar(self, valor: float) -> bool:
        if valor > 0:
            self._saldo += valor
            print("Saldo realizado com sucesso!")
        else:
            print("Valor inválido!")
            return False
        return True
