from abc import ABC, abstractclassmethod, abstractproperty
import Conta


class Transacao(ABC):

    @abstractproperty
    @property
    def valor(self) -> float:
        pass

    @abstractclassmethod
    def registrar(self, conta: Conta):
        pass
