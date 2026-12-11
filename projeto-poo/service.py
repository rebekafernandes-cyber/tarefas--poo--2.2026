from pathlib import Path
from datetime import datetime
import json
from models.cliente import Cliente  
from models.clienteDAO import ClienteDAO
from models.entregador import Entregador
from models.entregadorDAO import EntregadorDAO
from models.categoria import Categoria
from models.categoriaDAO import CategoriaDAO
from models.produto import Produto      
from models.produtoDAO import ProdutoDAO

BASE = Path(__file__).resolve().parent
def _ler(nome):
    try:
        with (BASE / nome).open(encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def _gravar(nome, dados):
    with (BASE / nome).open('w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
def _proximo(registros):
    return max(
        (r.get('id', 0) for r in registros),
        default=0
    ) + 1


class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha, tipo='cliente'):
        if any(
            c.get_email().lower() == email.strip().lower()
            for c in Service.cliente_listar()
        ):
            raise ValueError('E-mail já cadastrado.')
        dao = ClienteDAO()
        obj = Cliente(0, nome, email, fone, senha, tipo)
        dao.inserir(obj)
        return obj

    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        for c in Service.cliente_listar():
            if c.get_id() != int(id) and c.get_email().lower() == email.strip().lower():
                raise ValueError('E-mail já cadastrado.')
        atual = Service.cliente_listar_id(id)
        if not atual:
            raise ValueError('Usuário não encontrado.')

        ClienteDAO().atualizar(
            Cliente(id, nome, email, fone, senha, atual.get_tipo())
        )

    @staticmethod
    def cliente_excluir(id):
        if any(
            p['cliente_id'] == int(id)
            for p in Service.pedido_listar()
        ):
            raise ValueError('Usuário possui pedidos cadastrados.')

        ClienteDAO().excluir(id)
    @staticmethod
    def cliente_autenticar(email, senha,cliente):
       return {
    "id": cliente.get_id(),
    "nome": cliente.get_nome(),
    "tipo": cliente.get_tipo(),
    "email": cliente.get_email()
}
    @staticmethod
    def entregador_inserir(nome, email, fone, senha):
        if any(
            c.get_email().lower() == email.strip().lower()
            for c in Service.cliente_listar()
        ):
            raise ValueError('E-mail já cadastrado.')

        obj = Entregador(0, nome, email, fone, senha)
        ClienteDAO().inserir(obj)
        return obj

    @staticmethod
    def entregador_listar():
        return [
            c for c in Service.cliente_listar()
            if c.get_tipo() == 'entregador'
        ]

    @staticmethod
    def entregador_atualizar(id, nome, email, fone, senha):
        u = Service.cliente_listar_id(id)

        if not u or u.get_tipo() != 'entregador':
            raise ValueError('Entregador não encontrado.')

        Service.cliente_atualizar(id, nome, email, fone, senha)

    @staticmethod
    def entregador_excluir(id):
        Service.cliente_excluir(id)
    @staticmethod
    def categoria_inserir(descricao):
        if any(
            c.descricao.lower() == descricao.strip().lower()
            for c in Service.categoria_listar()
        ):
            raise ValueError('Categoria já cadastrada.')

        CategoriaDAO().inserir(Categoria(0, descricao))
    @staticmethod
    def minhas_entregas(entregador_id):
        pedidos = Service.pedido_listar()
        return [
            p for p in pedidos
            if p.get('entregador_id') == int(entregador_id)
        ]


    @staticmethod
    def confirmar_entrega(pedido_id, entregador_id):
        pedidos = Service.pedido_listar()
        for p in pedidos:
            if (
            p['id'] == int(pedido_id)
            and p.get('entregador_id') == int(entregador_id)
        ):
                if p.get('status') != 'Pedido enviado':
                    raise ValueError(
                    'Este pedido não está aguardando entrega.'
                )

            p['status'] = 'Pedido entregue'
            p['entregue_em'] = datetime.now().strftime(
                '%d/%m/%Y %H:%M'
            )

            _gravar('pedidos.json', pedidos)
            return

        raise ValueError(
            'Entrega não encontrada para este entregador.'
        )

    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        CategoriaDAO().atualizar(Categoria(id, descricao))

    @staticmethod
    def categoria_excluir(id):
        if any(
            p.idCategoria == int(id)
            for p in Service.produto_listar()
        ):
            raise ValueError('Categoria possui produtos cadastrados.')

        CategoriaDAO().excluir(id)
    @staticmethod
    def produto_inserir(descricao, preco, estoque, idCategoria, imagem=''):
        if any(
            p.descricao.lower() == descricao.strip().lower()
            for p in Service.produto_listar()
        ):
            raise ValueError('Produto já cadastrado.')

        ProdutoDAO().inserir(
            Produto(0, descricao, preco, estoque, idCategoria, imagem)
        )

    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, idCategoria, imagem=None):
        atual = Service.produto_listar_id(id)

        if not atual:
            raise ValueError('Produto não encontrado.')

        ProdutoDAO().atualizar(
            Produto(
                id,
                descricao,
                preco,
                estoque,
                idCategoria,
                atual.imagem if imagem is None else imagem
            )
        )

    @staticmethod
    def produto_excluir(id):
        if any(
            i['produto_id'] == int(id)
            for p in Service.pedido_listar()
            for i in p['itens']
        ):
            raise ValueError('Produto já foi vendido.')

        ProdutoDAO().excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        if float(percentual) == 0:
            raise ValueError('O percentual não pode ser zero.')

        dao = ProdutoDAO()

        for p in dao.listar():
            novo = p.preco * (1 + float(percentual) / 100)

            if novo < 0:
                raise ValueError('O preço não pode ser negativo.')

            p.preco = round(novo, 2)
            dao.atualizar(p)
    @staticmethod
    def cliente_criar_admin():
        if not any(
            c.get_email() == 'admin'
            for c in Service.cliente_listar()
        ):
            Service.cliente_inserir(
                'admin',
                'admin',
                'fone',
                '1234'
            )

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {
                    'id': c.get_id(),
                    'nome': c.get_nome(),
                    'tipo': c.get_tipo(),
                    'email': c.get_email()
                }

        return None
    
    @staticmethod
    def pedido_listar():
        return _ler('pedidos.json')

    @staticmethod
    def pedido_comprar(usuario_id, usuario_nome, carrinho):
        if not carrinho:
            raise ValueError('O carrinho está vazio.')

        dao = ProdutoDAO()
        itens = []
        total = 0

        for item in carrinho:
            p = dao.listar_id(item['produto_id'])
            qtd = int(item['quantidade'])

            if not p or qtd <= 0 or p.estoque < qtd:
                raise ValueError(
                    'Estoque insuficiente ou produto inexistente.'
                )

            itens.append({
                'produto_id': p.id,
                'descricao': p.descricao,
                'preco': p.preco,
                'quantidade': qtd,
                'subtotal': round(p.preco * qtd, 2),
                'imagem': p.imagem
            })

            total += p.preco * qtd

        for item in itens:
            p = dao.listar_id(item['produto_id'])
            p.estoque -= item['quantidade']
            dao.atualizar(p)

        pedidos = Service.pedido_listar()

        pedido = {
            'id': _proximo(pedidos),
            'cliente_id': int(usuario_id),
            'cliente_nome': usuario_nome,
            'data': datetime.now().strftime('%d/%m/%Y %H:%M'),
            'itens': itens,
            'total': round(total, 2),
            'status': 'Pedido realizado',
            'entregador_id': None,
            'entregador_nome': None
        }

        pedidos.append(pedido)
        _gravar('pedidos.json', pedidos)

        return pedido

    @staticmethod
    def minhas_compras(usuario_id):
        return [
            p for p in Service.pedido_listar()
            if p['cliente_id'] == int(usuario_id)
        ]

    @staticmethod
    def listar_vendas():
        return Service.pedido_listar()
    @staticmethod
    def entregador_inserir(nome, email, fone, senha):
        return Service.cliente_inserir(
            nome, email, fone, senha, tipo='entregador'
        )

    @staticmethod
    def entregador_listar():
        return [
            c for c in Service.cliente_listar()
            if c.get_tipo() == 'entregador'
        ]

    @staticmethod
    def entregador_atualizar(id, nome, email, fone, senha):
        entregador = Service.cliente_listar_id(id)

        if not entregador or entregador.get_tipo() != 'entregador':
            raise ValueError('Entregador não encontrado.')

        Service.cliente_atualizar(id, nome, email, fone, senha)

    @staticmethod
    def entregador_excluir(id):
        entregador = Service.cliente_listar_id(id)

        if not entregador or entregador.get_tipo() != 'entregador':
            raise ValueError('Entregador não encontrado.')

        Service.cliente_excluir(id)

    @staticmethod
    def pedido_atribuir_entregador(pedido_id, entregador_id):
        pedidos = Service.pedido_listar()
        entregador = Service.cliente_listar_id(entregador_id)

        if not entregador or entregador.get_tipo() != 'entregador':
            raise ValueError('Selecione um entregador válido.')

        for p in pedidos:
            if p['id'] == int(pedido_id):

                if p.get('status') != 'Pedido realizado':
                    raise ValueError('Este pedido já foi distribuído.')

                p['entregador_id'] = entregador.get_id()
                p['entregador_nome'] = entregador.get_nome()
                p['status'] = 'Pedido enviado'

                _gravar('pedidos.json', pedidos)
                return

        raise ValueError('Pedido não encontrado.')
   
    @staticmethod
    def minhas_entregas(entregador_id):
        return [
            p for p in Service.pedido_listar()
            if p.get('entregador_id') == int(entregador_id)
        ]
    @staticmethod
    def confirmar_entrega(pedido_id, entregador_id):
        pedidos = Service.pedido_listar()
        for p in pedidos:
            if (
            p['id'] == int(pedido_id)
            and p.get('entregador_id') == int(entregador_id)
        ):
                if p.get('status') not in ['Pedido enviado', 'Enviado']:
                    raise ValueError(
                    'Este pedido não está aguardando entrega.'
                )

            p['status'] = 'Pedido entregue'
            p['entregue_em'] = datetime.now().strftime(
                '%d/%m/%Y %H:%M'
            )

            _gravar('pedidos.json', pedidos)
            return

        raise ValueError(
            'Entrega não encontrada para este entregador.'
        )

    @staticmethod
    def salvar_sugestao(cliente_nome, texto):
        texto = texto.strip()

        if not texto:
            raise ValueError("Digite uma sugestão antes de enviar.")

        arquivo = BASE / "arquivosJSON" / "sugestoes.json"
        arquivo.parent.mkdir(parents=True, exist_ok=True)

        try:
            with arquivo.open("r", encoding="utf-8") as f:
                sugestoes = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            sugestoes = []

        sugestoes.append({
            "nome": cliente_nome,
            "texto": texto,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        })

        with arquivo.open("w", encoding="utf-8") as f:
            json.dump(sugestoes, f, ensure_ascii=False, indent=4)

    @staticmethod
    def listar_sugestoes():
        arquivo = BASE / "arquivosJSON" / "sugestoes.json"

        try:
            with arquivo.open("r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []