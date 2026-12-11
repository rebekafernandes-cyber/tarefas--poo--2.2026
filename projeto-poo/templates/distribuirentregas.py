import streamlit as st
from service import Service


class DistribuirEntregaUI:

    @staticmethod
    def main():
        st.header("Distribuir entregas")

        pedidos = Service.pedido_listar()

        disponiveis = [
            p for p in pedidos
            if p.get("status") == "Pedido realizado"
        ]

        entregadores = Service.entregador_listar()

        if not disponiveis:
            st.info("Não existem pedidos aguardando distribuição.")
            return

        if not entregadores:
            st.warning("Cadastre um entregador antes de distribuir pedidos.")
            return

        pedido = st.selectbox(
            "Selecione o pedido",
            disponiveis,
            format_func=lambda p: (
                f"Pedido #{p['id']} - "
                f"{p['cliente_nome']} - "
                f"R$ {p['total']:.2f}"
            )
        )

        entregador = st.selectbox(
            "Selecione o entregador",
            entregadores,
            format_func=lambda e: e.get_nome()
        )

        st.write(f"**Cliente:** {pedido['cliente_nome']}")
        st.write(f"**Total:** R$ {pedido['total']:.2f}")

        if st.button("Distribuir pedido"):
            try:
                Service.pedido_atribuir_entregador(
                    pedido['id'],
                    entregador.get_id()
                )

                st.success(
                    f"Pedido #{pedido['id']} atribuído a "
                    f"{entregador.get_nome()}!"
                )
                st.rerun()

            except ValueError as erro:
                st.error(str(erro))