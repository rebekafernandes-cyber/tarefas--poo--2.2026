import streamlit as st
from service import Service

class EntregadoresUI:

    @staticmethod
    def main():
        st.header('Cadastro de entregadores')

        with st.form('novo_entregador'):
            nome = st.text_input('Nome')
            email = st.text_input('E-mail')
            fone = st.text_input('Telefone')
            senha = st.text_input('Senha', type='password')

            salvar = st.form_submit_button('Cadastrar entregador')

        if salvar:
            try:
                Service.entregador_inserir(
                    nome, email, fone, senha
                )

                st.success('Entregador cadastrado.')
                st.rerun()

            except ValueError as e:
                st.error(str(e))

        lista = Service.entregador_listar()

        if lista:
            e = st.selectbox(
                'Entregador para editar ou excluir',
                lista,
                format_func=lambda x: (
                    f'{x.get_nome()} — {x.get_email()}'
                )
            )

            n = st.text_input('Nome', e.get_nome())
            em = st.text_input('E-mail', e.get_email())
            f = st.text_input('Telefone', e.get_fone())
            s = st.text_input(
                'Senha',
                e.get_senha(),
                type='password'
            )

            c1, c2 = st.columns(2)

            if c1.button('Atualizar cadastro'):
                try:
                    Service.entregador_atualizar(
                        e.get_id(), n, em, f, s
                    )

                    st.success('Cadastro atualizado.')
                    st.rerun()

                except ValueError as x:
                    st.error(str(x))

            if c2.button('Excluir entregador'):
                try:
                    Service.entregador_excluir(e.get_id())
                    st.success('Entregador excluído.')
                    st.rerun()

                except ValueError as x:
                    st.error(str(x))

        else:
            st.info('Nenhum entregador cadastrado.')