import streamlit as st
import pandas as pd
from service import Service


class ListarVendasUI:

    @staticmethod
    def main():
        st.header("Listar vendas")

        pedidos = Service.listar_vendas()

        if not pedidos:
            st.info("Nenhuma venda realizada.")
            return

        dados = []

        for p in pedidos:
            dados.append({
                "Pedido": p["id"],
                "Cliente": p["cliente_nome"],
                "Data": p["data"],
                "Total": f"R$ {p['total']:.2f}",
                "Entregador": p.get("entregador_nome") or "Não atribuído",
                "Situação": p.get("status", "Pedido realizado")
            })

        st.dataframe(
            pd.DataFrame(dados),
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Detalhes dos pedidos")

        for p in pedidos:
            with st.expander(f"Pedido #{p['id']}"):
                st.write(f"**Cliente:** {p['cliente_nome']}")
                st.write(f"**Data:** {p['data']}")
                st.write(f"**Entregador:** {p.get('entregador_nome') or 'Não atribuído'}")
                st.write(f"**Situação:** {p.get('status', 'Pedido realizado')}")

                st.write("**Produtos:**")

                for item in p["itens"]:
                    st.write(
                        f"{item['descricao']} - "
                        f"{item['quantidade']} x "
                        f"R$ {item['preco']:.2f}"
                    )
                st.write(f"**Total: R$ {p['total']:.2f}**")