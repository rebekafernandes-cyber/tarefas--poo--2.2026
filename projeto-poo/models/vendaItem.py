class VendaItem:
    def __init__(self, produto_id, descricao, preco, quantidade):
        if float(preco) < 0: raise ValueError("O preço do item da venda não pode ser negativo.")
        if int(quantidade) < 0: raise ValueError("A quantidade do item da venda não pode ser negativa.")
        self.produto_id = int(produto_id)
        self.descricao = str(descricao)
        self.preco = float(preco)
        self.quantidade = int(quantidade)
        self.subtotal = self.preco * self.quantidade