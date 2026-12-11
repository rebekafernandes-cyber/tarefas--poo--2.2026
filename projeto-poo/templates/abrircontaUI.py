import streamlit as st
from service import Service

class AbrirContaUI:

    @staticmethod
    def main():
        st.header('Abrir conta')

        tipo = st.radio(
            'Tipo de conta',
            ['Cliente', 'Entregador'],
            horizontal=True
        )
        nome = st.text_input('Nome')
        email = st.text_input('E-mail')
        fone = st.text_input('Telefone')
        senha = st.text_input('Senha', type='password')
        if st.button('Criar conta'):
            try:
                if tipo == 'Entregador':
                    Service.entregador_inserir(
                        nome, email, fone, senha
                    )
                else:
                    Service.cliente_inserir(
                        nome, email, fone, senha
                    )
                st.success('Conta criada! Faça login para continuar.')
            except ValueError as e:
                st.error(str(e))