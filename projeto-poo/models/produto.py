class Produto:
    def __init__(self, id, descricao, preco, estoque, idCategoria):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.estoque = estoque
        self.idCategoria = idCategoria
        if not str(descricao).strip(): raise ValueError("A descrição do produto não pode ficar vazia.")
        if float(preco) < 0: raise ValueError("O preço do produto não pode ser negativo.")
        if int(estoque) < 0: raise ValueError("O estoque do produto não pode ser negativo.")
        self.id, self.descricao = id, descricao.strip()
    def __str__(self):
        return f"{self.id} - {self.descricao} - R$ {self.preco:.2f} - Estoque: {self.estoque} - Categoria: {self.idCategoria}"
    def set_id(self, id):
        self.id = id
    def get_id(self):
        return self.id
    def set_descricao(self, descricao):
        self.descricao = descricao
    def get_descricao(self):
        return self.descricao
    def set_estoque(self, estoque):
        self.estoque = estoque
    def get_estoque(self):
        return self.estoque
    def get_preco(self):
        return self.preco           
    def set_preco(self, preco):
        self.preco = preco
    def set_idCategoria(self, idCategoria):
        self.idCategoria = idCategoria
    def get_idCategoria(self):
        return self.idCategoria
    def to_json(self):  
        dic = {}
        dic["id"] = self.id
        dic["descricao"] = self.descricao
        dic["preco"] = self.preco
        dic["estoque"] = self.estoque
        dic["idCategoria"] = self.idCategoria
        return dic
    @staticmethod
    def from_json(dic):
        return Produto(dic["id"], dic["descricao"], dic["preco"], dic["estoque"], dic["idCategoria"])