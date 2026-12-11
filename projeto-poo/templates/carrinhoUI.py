import streamlit as st
from pathlib import Path
from service import Service

class CarrinhoUI:
    @staticmethod
    def main():
        st.header('Meu Carrinho')
        carrinho = st.session_state.get('carrinho', [])
        if not carrinho:
            st.info('Seu carrinho está vazio.')
            return
        total = 0
        for item in carrinho:
            p = Service.produto_listar_id(item['produto_id'])
            if not p:
                continue
            subtotal = p.preco * item['quantidade']
            total += subtotal
            col1, col2 = st.columns([1, 4])
            with col1:
                arq = (
                    Path(__file__).resolve().parent.parent / p.imagem
                    if p.imagem else None)
                if arq and arq.exists():
                    st.image(str(arq), width=100)
            with col2:
                st.write(
                    f'{p.descricao} | {item["quantidade"]} '
                    f'x R$ {p.preco:.2f} = R$ {subtotal:.2f}')
        st.subheader(f'Total: R$ {total:.2f}')
        c1, c2 = st.columns(2)
        if c1.button('Esvaziar carrinho'):
            st.session_state['carrinho'] = []
            st.rerun()
        if c2.button('Comprar carrinho'):
            try:
                Service.pedido_comprar(
                    st.session_state['usuario_id'],
                    st.session_state['usuario_nome'],
                    carrinho)
                st.session_state['carrinho'] = []
                st.success('Compra realizada!')
                st.rerun()
            except ValueError as e:
                st.error(str(e))
