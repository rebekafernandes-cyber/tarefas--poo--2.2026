import streamlit as st
from pathlib import Path
from service import Service
class MinhasComprasUI:
    @staticmethod
    def main():
        st.header("Minhas compras")

        pedidos = Service.minhas_compras(
            st.session_state["usuario_id"]
        )

        if not pedidos:
            st.info("Você ainda não realizou compras.")
            return

        for p in reversed(pedidos):
            with st.expander(
                f"Pedido #{p['id']} - R$ {p['total']:.2f}"
            ):
                st.write(f"**Data:** {p['data']}")

                st.write(
                    f"**Situação:** {p.get('status', 'Pedido realizado')}"
                )

                st.write(
                    f"**Entregador:** "
                    f"{p.get('entregador_nome') or 'Aguardando distribuição'}"
                )

                st.write("**Produtos:**")

                for item in p["itens"]:
                    st.write(
                        f"{item['descricao']} - "
                        f"{item['quantidade']} x "
                        f"R$ {item['preco']:.2f}"
                    )

                st.write(f"**Total: R$ {p['total']:.2f}**")