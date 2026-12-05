from datetime import datetime

class Venda:
    def __init__(self, id, cliente_id, cliente_nome, data, itens, total):
        if isinstance(data, str):
            try: data = datetime.strptime(data, "%d/%m/%Y %H:%M")
            except ValueError: raise ValueError("Data da venda inválida.")
        if data > datetime.now(): raise ValueError("A data da venda não pode estar no futuro.")
        if float(total) < 0: raise ValueError("O total da venda não pode ser negativo.")
        self.id, self.cliente_id, self.cliente_nome = id, cliente_id, cliente_nome
        self.data, self.itens, self.total = data, itens, float(total)