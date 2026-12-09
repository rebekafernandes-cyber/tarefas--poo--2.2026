from retangulo import Retangulo

class Quadrado(Retangulo):
    def __init__(self, lado):
        super().__init__(lado, lado)

if __name__ == "__main__":
    quadrado = Quadrado(5)
    print("Área:", quadrado.CalcArea())
    print("Diagonal:", quadrado.CalcDiagonal())
    print(quadrado.ToString())