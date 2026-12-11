import math

class Retangulo:
    def __init__(self, b, h):
        self.__b = b
        self.__h = h

    def GetBase(self):
        return self.__b

    def GetAltura(self):
        return self.__h

    def CalcArea(self):
        return self.__b * self.__h

    def CalcDiagonal(self):
        return math.sqrt(self.__b ** 2 + self.__h ** 2)

    def ToString(self):
        return "Base: " + str(self.__b) + " - Altura: " + str(self.__h) + " - Área: " + str(self.CalcArea()) + " - Diagonal: " + str(self.CalcDiagonal())
