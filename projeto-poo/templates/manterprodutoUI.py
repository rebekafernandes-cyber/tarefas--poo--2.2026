import streamlit as st
import pandas as pd
from pathlib import Path
from service import Service

class ManterProdutoUI:

    @staticmethod
    def _salvar_imagem(upload, produto_id):
        if upload is None:
            return None
        pasta = (
            Path(__file__).resolve().parent.parent / 'imagens'
        )
        pasta.mkdir(exist_ok=True)
        ext = Path(upload.name).suffix.lower() or '.png'
        nome = f'produto_{produto_id}{ext}'
        (pasta / nome).write_bytes(upload.getvalue())
        return f'imagens/{nome}'

    @staticmethod
    def main():
        st.header('Cadastro de Produtos')
        categorias = Service.categoria_listar()
        if not categorias:
            st.warning(
                'Cadastre uma categoria antes de inserir produtos.'
            )
            return
        st.subheader('Inserir produto')
        with st.form('produto_form'):
            desc = st.text_input('Descrição')
            preco = st.number_input(
                'Preço',
                min_value=0.0,
                step=1.0
            )
            estoque = st.number_input(
                'Estoque',
                min_value=0,
                step=1
            )
            cat = st.selectbox(
                'Categoria',
                categorias,
                format_func=lambda c: c.descricao
            )
            imagem = st.file_uploader(
                'Imagem do produto',
                type=['png', 'jpg', 'jpeg', 'webp']
            )
            enviar = st.form_submit_button('Inserir')
        if enviar:
            try:
                if not desc.strip():
                    raise ValueError('Informe a descrição.')

                proximo = max(
                    (p.id for p in Service.produto_listar()),
                    default=0
                ) + 1
                caminho = ManterProdutoUI._salvar_imagem(
                    imagem,
                    proximo
                )
                Service.produto_inserir(
                    desc,
                    preco,
                    int(estoque),
                    cat.get_id(),
                    caminho or ''
                )
                st.success('Produto inserido.')
                st.rerun()
            except ValueError as e:
                st.error(str(e))
        produtos = Service.produto_listar()
        if produtos:
            st.subheader('Produtos cadastrados')
            st.dataframe(
                pd.DataFrame([
                    {
                        'ID': p.id,
                        'Descrição': p.descricao,
                        'Preço': p.preco,
                        'Estoque': p.estoque,
                        'Categoria': p.idCategoria,
                        'Imagem': p.imagem
                    }
                    for p in produtos
                ]),
                use_container_width=True
            )
            op = st.selectbox(
                'Produto para alterar ou excluir',
                [p.id for p in produtos]
            )
            p = Service.produto_listar_id(op)
            with st.form('editar_produto'):
                desc2 = st.text_input(
                    'Descrição',
                    p.descricao
                )
                preco2 = st.number_input(
                    'Preço',
                    min_value=0.0,
                    value=float(p.preco)
                )
                estoque2 = st.number_input(
                    'Estoque',
                    min_value=0,
                    value=int(p.estoque)
                )
                cat2 = st.selectbox(
                    'Categoria',
                    categorias,
                    index=next(
                        (
                            i for i, c in enumerate(categorias)
                            if c.get_id() == p.idCategoria
                        ),
                        0
                    ),
                    format_func=lambda c: c.descricao
                )
                novo_upload = st.file_uploader(
                    'Substituir imagem (opcional)',
                    type=['png', 'jpg', 'jpeg', 'webp'],
                    key='edit_img'
                )
                atualizar = st.form_submit_button(
                    'Atualizar produto'
                )
            if p.imagem and (
                Path(__file__).resolve().parent.parent / p.imagem
            ).exists():
                st.image(
                    str(
                        Path(__file__).resolve().parent.parent
                        / p.imagem
                    ),
                    width=160
                )
            if atualizar:
                try:
                    caminho = ManterProdutoUI._salvar_imagem(
                        novo_upload,
                        p.id
                    )

                    Service.produto_atualizar(
                        op,
                        desc2,
                        preco2,
                        int(estoque2),
                        cat2.get_id(),
                        caminho
                    )
                    st.success('Produto atualizado.')
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))
            if st.button('Excluir produto'):
                try:
                    Service.produto_excluir(op)
                    st.success('Produto excluído.')
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))