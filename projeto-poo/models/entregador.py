from models.cliente import Cliente

class Entregador(Cliente):
    """Entregador é um tipo especializado de usuário do sistema."""

    def __init__(self, id, nome, email, fone, senha):
        super().__init__(
            id,
            nome,
            email,
            fone,
            senha,
            'entregador'
        )

    @staticmethod
    def from_json(dic):
        if dic.get('tipo', 'cliente') != 'entregador':
            return Cliente.from_json(dic)

        return Entregador(
            dic['id'],
            dic['nome'],
            dic['email'],
            dic.get('fone', ''),
            dic.get('senha', '')
        )