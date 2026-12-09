from figura3d import Figura3D
import math

class Esfera(Figura3D):
    def __init__(self, raio):
        self.__raio = raio

    def GetVolume(self):
        return (4 / 3) * math.pi * self.__raio ** 3
