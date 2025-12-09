import Conta
import Cliente
import Saque


class ContaCorrente(Conta.Conta):

    def __init__(
        self, cliente: Cliente, numero: int, limite: float = 500, limite_saque: int = 3
    ):
        super().__init__(numero, cliente)
        self._limite: float = limite
        self._limites_saque = limite_saque

    def sacar(self, valor: float) -> bool:
        # Verificar se execedeu o número de saques
        num_saques = 0

        historico = self.historico.transacoes

        # Faz a filtragem por tipo de transação
        for hist in historico:
            if hist == Saque.__class__.__name__:
                num_saques += 1

        if num_saques > self._limites_saque:
            print("Excedeu o limites de saque.")
        elif valor > self._limite:
            print("Operação falhou. Valor de saque excedido.")
        else:
            return super().sacar(
                valor
            )  # Verificar isso aqui ou se é utilizando a super().sacar(valor)
        return False

    def __srt__(self):
        return f"""
            Agência:\t{self.agencia}
            C\C:\t\t{self.numero}
            Titular:\t{self.cliente}
        """
