import streamlit as st
import pandas as pd
from service import Service

class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Vendas realizadas")
        pedidos = Service.listar_vendas()
        if not pedidos:
            st.info("Nenhuma venda realizada.")
        else:
            dados = [{"Pedido":p["id"],"Cliente":p["cliente_nome"],
                      "Data":p["data"],"Total":p["total"]} for p in pedidos]
            st.dataframe(pd.DataFrame(dados), use_container_width=True)
            for p in pedidos:
                with st.expander(f"Detalhes do pedido #{p['id']}"):
                    for item in p["itens"]:
                        st.write(f"{item['descricao']} - {item['quantidade']} x R$ {item['preco']:.2f}")
        entregadores = Service.entregador_listar()
        for p in pedidos:
            with st.expander(
                f"Pedido #{p['id']} — {p.get('status', 'Pedido realizado')}" ):
                st.write(
                    'Cliente:',
                    p['cliente_nome'],
                    '| Total: R$',
                    f"{p['total']:.2f}" )
                for item in p['itens']:
                    st.write(
                        f"{item['descricao']} — "
                        f"{item['quantidade']} x "
                        f"R$ {item['preco']:.2f}")
                if entregadores:
                    escolhido = st.selectbox(
                        'Atribuir entregador',
                        entregadores,
                        index=next(
                            (
                                i for i, e in enumerate(entregadores)
                                if e.get_id() == p.get('entregador_id')),0),
                        format_func=lambda e: e.get_nome(),
                        key=f"ent_{p['id']}"  )
                    if st.button(
                        'Salvar atribuição',
                        key=f"atribuir_{p['id']}" ):
                        try:
                            Service.pedido_atribuir_entregador(
                                p['id'],
                                escolhido.get_id())
                            st.success('Entrega atribuída.')
                            st.rerun()
                        except ValueError as e:
                            st.error(str(e))  
                    else: st.warning('Cadastre um entregador para distribuir pedidos.')