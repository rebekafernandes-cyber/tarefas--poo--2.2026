import streamlit as st
from service import Service


class SugestoesUI:

    @staticmethod
    def main():

        admin = st.session_state.get("usuario_nome") == "admin"

        st.header("Mural de sugestões")

        # TELA DO ADMINISTRADOR
        if admin:
            st.subheader("Sugestões enviadas")

            sugestoes = Service.listar_sugestoes()

            if not sugestoes:
                st.info("Nenhuma sugestão enviada ainda.")

            else:
                for s in reversed(sugestoes):
                    with st.container(border=True):
                        st.caption(
                            f"{s['nome']} • {s['data']}"
                        )
                        st.write(s['texto'])

        # TELA DO CLIENTE
        else:
            st.write(
                "Envie uma ideia ou observação para melhorar o sistema."
            )

            with st.form("form_sugestao"):
                texto = st.text_area("Sua sugestão")

                enviar = st.form_submit_button("Enviar sugestão")

                if enviar:
                    try:
                        Service.salvar_sugestao(
                            st.session_state["usuario_nome"],
                            texto
                        )

                        st.success("Sugestão enviada com sucesso!")

                    except ValueError as e:
                        st.error(str(e))