
class Frete:
    def __init__(self, d, p):
        self.__distancia = d
        self.__peso = p

    def GetDistancia(self):
        return self.__distancia

    def GetPeso(self):
        return self.__peso

    def ValorFrete(self):
        return self.__distancia * self.__peso * 0.01

    def ToString(self):
        return "Distância: " + str(self.__distancia) + " Km - Peso: " + str(self.__peso) + " Kg - Frete: R$ " + str(self.ValorFrete())
