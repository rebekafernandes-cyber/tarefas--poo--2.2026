import streamlit as st
from service import Service


class EntregadoresUI:

    @staticmethod
    def main():
        st.header("Manter cadastro de entregadores")

        aba1, aba2, aba3 = st.tabs([
            "Listar",
            "Cadastrar",
            "Atualizar / Excluir"
        ])

        with aba1:
            EntregadoresUI.listar()

        with aba2:
            EntregadoresUI.inserir()

        with aba3:
            EntregadoresUI.gerenciar()

    @staticmethod
    def listar():
        entregadores = Service.entregador_listar()

        if not entregadores:
            st.info("Nenhum entregador cadastrado.")
            return

        for e in entregadores:
            with st.container(border=True):
                st.write(f"**Nome:** {e.get_nome()}")
                st.write(f"**E-mail:** {e.get_email()}")
                st.write(f"**Telefone:** {e.get_fone()}")

    @staticmethod
    def inserir():
        nome = st.text_input("Nome", key="ent_nome")
        email = st.text_input("E-mail", key="ent_email")
        fone = st.text_input("Telefone", key="ent_fone")
        senha = st.text_input(
            "Senha",
            type="password",
            key="ent_senha"
        )

        if st.button("Cadastrar entregador"):
            try:
                Service.entregador_inserir(
                    nome, email, fone, senha
                )
                st.success("Entregador cadastrado com sucesso!")
                st.rerun()

            except ValueError as erro:
                st.error(str(erro))

    @staticmethod
    def gerenciar():
        entregadores = Service.entregador_listar()

        if not entregadores:
            st.info("Nenhum entregador cadastrado.")
            return

        selecionado = st.selectbox(
            "Selecione o entregador",
            entregadores,
            format_func=lambda e: (
                f"{e.get_nome()} - {e.get_email()}"
            ),
            key="ent_selecionado"
        )

        nome = st.text_input(
            "Nome",
            value=selecionado.get_nome(),
            key="ent_nome_atualizar"
        )
        email = st.text_input(
            "E-mail",
            value=selecionado.get_email(),
            key="ent_email_atualizar"
        )
        fone = st.text_input(
            "Telefone",
            value=selecionado.get_fone(),
            key="ent_fone_atualizar"
        )
        senha = st.text_input(
            "Senha",
            value=selecionado.get_senha(),
            type="password",
            key="ent_senha_atualizar"
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Atualizar entregador"):
                try:
                    Service.entregador_atualizar(
                        selecionado.get_id(),
                        nome,
                        email,
                        fone,
                        senha
                    )
                    st.success("Cadastro atualizado!")
                    st.rerun()

                except ValueError as erro:
                    st.error(str(erro))

        with col2:
            if st.button("Excluir entregador"):
                try:
                    Service.entregador_excluir(
                        selecionado.get_id()
                    )
                    st.success("Entregador excluído!")
                    st.rerun()

                except ValueError as erro:
                    st.error(str(erro))