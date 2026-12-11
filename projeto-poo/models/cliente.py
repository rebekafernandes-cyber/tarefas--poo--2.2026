class Cliente:

    def __init__(self, id, nome, email, fone, senha, tipo):
        if not str(nome).strip():
            raise ValueError('O nome não pode ficar vazio.')

        if not str(email).strip():
            raise ValueError('O e-mail não pode ficar vazio.')

        if not str(senha).strip():
            raise ValueError('A senha não pode ficar vazia.')

        self.id = int(id)
        self.nome = nome.strip()
        self.email = email.strip()
        self.fone = fone
        self.senha = senha
        self.tipo = tipo

    def __str__(self):
        return f'{self.id} - {self.nome} - {self.email} - {self.fone} - {self.senha} - ({self.tipo})'

    def set_id(self, id):
        self.id = int(id)

    def get_id(self):
        return self.id

    def get_nome(self):
        return self.nome

    def get_email(self):
        return self.email

    def get_fone(self):
        return self.fone

    def get_senha(self):
        return self.senha

    def set_nome(self, nome):
        self.nome = nome

    def set_email(self, email):
        self.email = email

    def set_fone(self, fone):
        self.fone = fone

    def set_senha(self, senha):
        self.senha = senha  

    def get_tipo(self):
        return self.tipo
    
    def set_tipo(self, tipo):   
        self.tipo = tipo

    def to_json(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'email': self.email,
            'fone': self.fone,
            'senha': self.senha,
            'tipo': self.tipo
        }

    @staticmethod
    def from_json(dic):
        if dic.get('tipo', 'cliente') == 'entregador':
            from models.entregador import Entregador

            return Entregador(
                dic['id'],
                dic['nome'],
                dic['email'],
                dic.get('fone', ''),
                dic.get('senha', '')
            )

        return Cliente(
            dic['id'],
            dic['nome'],
            dic['email'],
            dic.get('fone', ''),
            dic.get('senha', ''),
            dic.get('tipo', 'cliente')
        )