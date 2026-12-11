
import streamlit as st
from service import Service
class ManterEntregadoresUI:

    @staticmethod
    def main():
        st.title("Manter cadastro de entregadores")

        aba1, aba2, aba3 = st.tabs([
            "Listar entregadores",
            "Cadastrar entregador",
            "Atualizar / Excluir"
        ])

        # LISTAR ENTREGADORES
        with aba1:
            st.subheader("Entregadores cadastrados")

            entregadores = Service.entregador_listar()

            if entregadores:
                for entregador in entregadores:
                    st.write("---")
                    st.write(f"**ID:** {entregador.get_id()}")
                    st.write(f"**Nome:** {entregador.get_nome()}")
                    st.write(f"**E-mail:** {entregador.get_email()}")
                    st.write(f"**Telefone:** {entregador.get_fone()}")
            else:
                st.info("Nenhum entregador cadastrado.")

        # CADASTRAR ENTREGADOR
        with aba2:
            st.subheader("Cadastrar novo entregador")

            with st.form("form_cadastrar_entregador"):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                senha = st.text_input("Senha", type="password")

                cadastrar = st.form_submit_button("Cadastrar")

                if cadastrar:
                    if not nome or not email or not fone or not senha:
                        st.warning("Preencha todos os campos.")
                    else:
                        try:
                            Service.entregador_inserir(
                                nome, email, fone, senha
                            )
                            st.success("Entregador cadastrado com sucesso!")
                            st.rerun()
                        except ValueError as erro:
                            st.error(str(erro))

        # ATUALIZAR OU EXCLUIR
        with aba3:
            st.subheader("Gerenciar entregadores")

            entregadores = Service.entregador_listar()

            if not entregadores:
                st.info("Não existem entregadores cadastrados.")
            else:
                opcoes = {
                    f"{e.get_id()} - {e.get_nome()}": e
                    for e in entregadores
                }

                selecionado = st.selectbox(
                    "Selecione um entregador",
                    options=list(opcoes.keys())
                )

                entregador = opcoes[selecionado]

                with st.form("form_atualizar_entregador"):
                    nome = st.text_input(
                        "Nome",
                        value=entregador.get_nome()
                    )
                    email = st.text_input(
                        "E-mail",
                        value=entregador.get_email()
                    )
                    fone = st.text_input(
                        "Telefone",
                        value=entregador.get_fone()
                    )
                    senha = st.text_input(
                        "Nova senha",
                        type="password"
                    )

                    atualizar = st.form_submit_button("Atualizar cadastro")

                    if atualizar:
                        if not nome or not email or not fone:
                            st.warning("Preencha os campos obrigatórios.")
                        else:
                            try:
                                Service.entregador_atualizar(
                                    entregador.get_id(),
                                    nome,
                                    email,
                                    fone,
                                    senha if senha else entregador.get_senha()
                                )
                                st.success("Cadastro atualizado!")
                                st.rerun()
                            except ValueError as erro:
                                st.error(str(erro))

                st.divider()

                if st.button(
                    "Excluir entregador",
                    type="primary",
                    key="excluir_entregador"
                ):
                    try:
                        Service.entregador_excluir(
                            entregador.get_id()
                        )
                        st.success("Entregador excluído com sucesso!")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))
