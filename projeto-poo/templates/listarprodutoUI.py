import streamlit as st
from pathlib import Path
from service import Service

class ListarProdutosUI:

    @staticmethod
    def main():
        st.header('Produtos disponíveis')
        produtos = Service.produto_listar()
        if not produtos:
            st.info('Nenhum produto cadastrado.')
        for p in produtos:
            with st.container(border=True):
                col1, col2 = st.columns([1, 3])
                with col1:
                    caminho = (
                        Path(__file__).resolve().parent.parent / p.imagem
                        if p.imagem else None
                    )

                    if caminho and caminho.exists():
                        st.image(
                            str(caminho),
                            use_container_width=True
                        )
                    else:
                        st.caption('Imagem não cadastrada')
                with col2:
                    st.subheader(p.descricao)
                    st.write(f'Preço: R$ {p.preco:.2f}')
                    st.write(f'Estoque: {p.estoque}')
                    if p.estoque > 0:
                        qtd = st.number_input(
                            'Quantidade',
                            min_value=1,
                            max_value=int(p.estoque),
                            value=1,
                            key=f'qtd_{p.id}'
                        )
                        if st.button(
                            'Adicionar ao carrinho',
                            key=f'add_{p.id}'
                        ):
                            carrinho = st.session_state.get(
                                'carrinho',
                                []
                            )
                            atual = next(
                                (
                                    x for x in carrinho
                                    if x['produto_id'] == p.id
                                ),
                                None
                            )
                            if atual:
                                atual['quantidade'] += int(qtd)
                            else:
                                carrinho.append({
                                    'produto_id': p.id,
                                    'quantidade': int(qtd)
                                })
                            st.session_state['carrinho'] = carrinho
                            st.success('Adicionado ao carrinho.')
                            st.rerun()