from figura3d import Figura3D

class Cubo(Figura3D):
    def __init__(self, lado):
        self.__lado = lado

    def GetVolume(self):
        return self.__lado ** 3
