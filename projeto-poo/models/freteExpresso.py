
from models.frete import Frete

class FreteExpresso(Frete):
    def __init__(self, d, p, s):
        super().__init__(d, p)
        self.__seguro = s

    def ValorFrete(self):
        return super().ValorFrete() * 2 + self.__seguro * 0.01

    def ToString(self):
        return "Distância: " + str(self.GetDistancia()) + " Km - Peso: " + str(self.GetPeso()) + " Kg - Seguro: R$ " + str(self.__seguro) + " - Frete: R$ " + str(self.ValorFrete())

if __name__ == "__main__":
    freteExpresso = FreteExpresso(5, 4, 10)
    print("Frete Expresso:", freteExpresso.ValorFrete())
    print(freteExpresso.ToString())