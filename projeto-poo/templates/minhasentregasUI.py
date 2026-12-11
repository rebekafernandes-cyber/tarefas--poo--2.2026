import streamlit as st
from service import Service

class MinhasEntregasUI:

    @staticmethod
    def main():
        st.header('Minhas entregas')
        pedidos = Service.minhas_entregas(
            st.session_state['usuario_id'] )
        if not pedidos:
            st.info('Você ainda não possui entregas atribuídas.' )
        for p in pedidos:
            with st.container(border=True):
                st.subheader(
                    f"Pedido #{p['id']} — "
                    f"{p.get('status', 'Enviado')}")
                st.write(
                    'Cliente:',
                    p['cliente_nome'],
                    '| Data:',
                    p['data'],
                    '| Total: R$',
                    f"{p['total']:.2f}")
                for item in p['itens']:
                    st.write(
                        f"{item['descricao']} — "
                        f"{item['quantidade']} unidade(s)" )
                if (
                    p.get('status') != 'Entregue'
                    and st.button(
                        'Confirmar entrega',
                        key=f"entregue_{p['id']}" )):
                    Service.confirmar_entrega(
                        p['id'],
                        st.session_state['usuario_id'])
                    st.success('Entrega confirmada!')
                    st.rerun()