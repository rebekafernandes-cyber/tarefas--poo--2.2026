from models.produto import Produto
from pathlib import Path
import json
from models.dao import DAO


class ProdutoDAO(DAO):
    def __init__(self):
        super().__init__("produtos.json", Produto)
