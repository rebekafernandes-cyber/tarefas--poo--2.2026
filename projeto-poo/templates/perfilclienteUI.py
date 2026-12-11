import streamlit as st
from service import Service


class PerfilClienteUI:

    @staticmethod
    def main():
        st.header("Meus dados")

        usuario_id = st.session_state.get("usuario_id")

        if usuario_id is None:
            st.error("Usuário não identificado.")
            return

        usuario = Service.cliente_listar_id(usuario_id)

        if not usuario:
            st.error("Não foi possível localizar seu cadastro.")
            return

        with st.form("form_perfil"):
            nome = st.text_input(
                "Nome",
                value=usuario.get_nome()
            )

            email = st.text_input(
                "E-mail",
                value=usuario.get_email()
            )

            fone = st.text_input(
                "Telefone",
                value=usuario.get_fone()
            )

            senha = st.text_input(
                "Senha",
                value=usuario.get_senha(),
                type="password"
            )

            atualizar = st.form_submit_button("Salvar alterações")

            if atualizar:
                try:
                    Service.cliente_atualizar(
                        usuario.get_id(),
                        nome,
                        email,
                        fone,
                        senha
                    )

                    st.success("Dados atualizados com sucesso!")

                except ValueError as erro:
                    st.error(str(erro))