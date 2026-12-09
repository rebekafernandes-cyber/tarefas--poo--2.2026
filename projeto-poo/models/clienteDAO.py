from pathlib import Path
from models.dao import DAO
from models.cliente import Cliente

class ClienteDAO(DAO):
    def __init__(self):
        super().__init__("clientes.json", Cliente)
    def listar(self):
        objetos = super().listar()
        objetos.sort(key=lambda x: x.get_nome())
        return objetos
