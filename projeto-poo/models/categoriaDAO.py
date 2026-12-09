from models.categoria import Categoria
from pathlib import Path
import json
from models.dao import DAO

class CategoriaDAO(DAO):
    def __init__(self):
        super().__init__("categorias.json", Categoria)
