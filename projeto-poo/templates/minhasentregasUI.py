
import streamlit as st
from service import Service


class MinhasEntregasUI:

    @staticmethod
    def main():
        st.title("Minhas entregas")

        entregador_id = st.session_state.get("usuario_id")

        if entregador_id is None:
            st.error("Entregador não identificado.")
            return

        entregas = Service.minhas_entregas(entregador_id)

        if not entregas:
            st.info("Você ainda não possui entregas atribuídas.")
            return

        for pedido in entregas:
            st.divider()

            st.subheader(f"Pedido #{pedido['id']}")

            st.write(f"**Cliente:** {pedido.get('cliente_nome', 'Não informado')}")
            st.write(f"**Data:** {pedido.get('data', 'Não informada')}")
            st.write(f"**Total:** R$ {pedido.get('total', 0):.2f}")
            st.write(f"**Situação:** {pedido.get('status', 'Não informado')}")

            st.write("**Produtos:**")

            for item in pedido.get("itens", []):
                st.write(
                    f"- {item.get('descricao', 'Produto')} "
                    f"(Quantidade: {item.get('quantidade', 0)})"
                )

            if pedido.get("status") in ["Pedido enviado", "Enviado"]:

                if st.button(
                    "Confirmar entrega",
                    key=f"confirmar_{pedido['id']}"
                ):
                    try:
                        Service.confirmar_entrega(
                            pedido['id'],
                            entregador_id
                        )

                        st.success("Entrega confirmada com sucesso!")
                        st.rerun()

                    except ValueError as erro:
                        st.error(str(erro))

            elif pedido.get("status") in ["Pedido entregue", "Entregue"]:
                st.success("Este pedido já foi entregue.")
                if pedido.get("entregue_em"):
                    st.write(
                        f"**Entregue em:** {pedido['entregue_em']}"
                    )

