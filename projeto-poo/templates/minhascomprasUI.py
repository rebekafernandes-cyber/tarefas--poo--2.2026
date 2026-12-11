import streamlit as st
from pathlib import Path
from service import Service

class MinhasComprasUI:
    @staticmethod
    def main():
        st.header('Minhas Compras')
        pedidos = Service.minhas_compras(
            st.session_state['usuario_id'] )
        if not pedidos:
            st.info('Você ainda não realizou compras.')
        for p in pedidos:
            with st.expander(
                f"Pedido {p['id']} - {p['data']} - R$ {p['total']:.2f}"):
                st.write(
                    'Situação:',
                    p.get('status', 'Pedido realizado'))
                if p.get('entregador_nome'):
                    st.write(
                        'Entregador:',
                        p['entregador_nome'])
                for item in p['itens']:
                    c1, c2 = st.columns([1, 4])
                    with c1:
                        arq = (
                            Path(__file__).resolve().parent.parent
                            / item.get('imagem', ''))
                        if item.get('imagem') and arq.exists():
                            st.image(str(arq), width=90)
                    with c2:
                        st.write(
                            f"{item['descricao']} - "
                            f"{item['quantidade']} x "
                            f"R$ {item['preco']:.2f} - "
                            f"Subtotal R$ "
                            f"{item.get('subtotal', item['preco'] * item['quantidade']):.2f}")
                st.write(f"Total: R$ {p['total']:.2f}")