from templates.manterclienteUI import ManterClienteUI
from templates.mantercategoriaUI import ManterCategoriaUI
from templates.manterprodutoUI import ManterProdutoUI
from templates.manterentregadoresUI import ManterEntregadoresUI
from templates.abrircontaUI import AbrirContaUI
from templates.loginUI import LoginUI
from templates.perfilclienteUI import PerfilClienteUI
from templates.listarprodutoUI import ListarProdutosUI
from templates.carrinhoUI import CarrinhoUI
from templates.minhascomprasUI import MinhasComprasUI
from templates.listarvendasUI import ListarVendasUI
from templates.reajusteUI import ReajustePrecoUI
from templates.entregadoresUI import EntregadoresUI
from templates.minhasentregasUI import MinhasEntregasUI
from templates.minhassugestõesUI import SugestoesUI
from templates.distribuirentregas import DistribuirEntregaUI
import streamlit as st
from service import Service

class IndexUI:
    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Clientes",
                "Categorias",
                "Produtos",
                "Manter entregadores",
                "Distribuir entregas",
                "Reajustar preços",
                "Listar vendas",
                "Sugestões"
            ]
        )

        if op == "Clientes":
            ManterClienteUI.main()

        elif op == "Categorias":
            ManterCategoriaUI.main()

        elif op == "Produtos":
            ManterProdutoUI.main()

        elif op == "Manter entregadores":
            EntregadoresUI.main()

        elif op == "Distribuir entregas":
            DistribuirEntregaUI.main()

        elif op == "Reajustar preços":
            ReajustePrecoUI.main()

        elif op == "Listar vendas":
            ListarVendasUI.main()

        elif op == "Sugestões":
            SugestoesUI.main()
    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox(
            'Menu',
            ['Entrar no Sistema', 'Abrir Conta']
        )

        if op == 'Entrar no Sistema':
            LoginUI.main()
        else:
            AbrirContaUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox(
            'Menu',
            [
                'Listar produtos',
                'Visualizar carrinho',
                'Minhas compras',
                'Meus dados',
                'Sugestões'
            ]
        )

        paginas = {
            'Listar produtos': ListarProdutosUI,
            'Visualizar carrinho': CarrinhoUI,
            'Minhas compras': MinhasComprasUI,
            'Meus dados': PerfilClienteUI,
            'Sugestões': SugestoesUI
        }

        paginas[op].main()
   
    @staticmethod
    def menu_entregador():
        op = st.sidebar.selectbox(
        "Menu do Entregador",
        [
            "Minhas entregas",
            "Meus dados"
        ]
    )

        if op == "Minhas entregas":
            MinhasEntregasUI.main()

        elif op == "Meus dados":
            PerfilClienteUI.main()

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button('Sair'):
            for k in [
                'usuario_id',
                'usuario_nome',
                'usuario_email',
                'usuario_tipo',
                'carrinho'
            ]:
                st.session_state.pop(k, None)

            st.rerun()

    @staticmethod
    def main():
        st.set_page_config(
            page_title='Comércio',
            page_icon='🛒',
            layout='wide'
        )

        Service.cliente_criar_admin()

        st.title('Sistema de Comércio Eletrônico')

        if 'usuario_id' not in st.session_state:
            IndexUI.menu_visitante()

        else:
            st.sidebar.write(
                'Bem-vindo(a), ' +
                st.session_state['usuario_nome']
            )

            tipo = st.session_state.get(
                'usuario_tipo',
                'usuario'
            )

            if st.session_state['usuario_nome'] == 'admin':
                IndexUI.menu_admin()

            elif tipo == 'entregador':
                IndexUI.menu_entregador()

            else:
                IndexUI.menu_cliente()

            IndexUI.sair_do_sistema()
IndexUI.main()