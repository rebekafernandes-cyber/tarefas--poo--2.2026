from models.dao import DAO
from models.entregador import Entregador

class EntregadorDAO(DAO):

    def __init__(self):
        super().__init__('entregadores.json', Entregador)

    def listar(self):
        return [
            u for u in super().listar()
            if u.get_tipo() == 'entregador'
        ]