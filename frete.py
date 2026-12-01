
from abc import ABC, abstractmethod


class ModalidadeFrete(ABC):

    @abstractmethod
    def calcular(self, peso_kg):
        pass


class FreteNormal(ModalidadeFrete):

    def calcular(self, peso_kg):
        return 5 + 2 * peso_kg


class FreteExpresso(ModalidadeFrete):

    def calcular(self, peso_kg):
        return 10 + 4 * peso_kg


class Pedido:

    def __init__(self, peso_kg):
        if peso_kg <= 0:
            raise ValueError("Peso inválido.")

        self._peso_kg = peso_kg

    def calcular_frete(self, modalidade):
        return modalidade.calcular(self._peso_kg)


pedido = Pedido(3)

print("Frete normal:", pedido.calcular_frete(FreteNormal()))
print("Frete expresso:", pedido.calcular_frete(FreteExpresso()))
