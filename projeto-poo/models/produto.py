class Produto:
    def __init__(self, id, descricao, preco, estoque, idCategoria, imagem=''):
        if not str(descricao).strip():
            raise ValueError('A descrição do produto não pode ficar vazia.')

        if float(preco) < 0:
            raise ValueError('O preço não pode ser negativo.')

        if int(estoque) < 0:
            raise ValueError('O estoque não pode ser negativo.')

        self.id = int(id)
        self.descricao = descricao.strip()
        self.preco = float(preco)
        self.estoque = int(estoque)
        self.idCategoria = int(idCategoria)
        self.imagem = imagem or ''

    def __str__(self):
        return f'{self.id} - {self.descricao} - R$ {self.preco:.2f}'

    def set_id(self, v):
        self.id = int(v)

    def get_id(self):
        return self.id

    def get_preco(self):
        return self.preco

    def set_preco(self, v):
        self.preco = float(v)

    def get_estoque(self):
        return self.estoque

    def set_estoque(self, v):
        self.estoque = int(v)

    def to_json(self):
        return {
            'id': self.id,
            'descricao': self.descricao,
            'preco': self.preco,
            'estoque': self.estoque,
            'idCategoria': self.idCategoria,
            'imagem': self.imagem
        }

    @staticmethod
    def from_json(d):
        return Produto(
            d['id'],
            d['descricao'],
            d['preco'],
            d['estoque'],
            d['idCategoria'],
            d.get('imagem', '')
        )