import streamlit as st
import dados
import pandas as pd

st.title("Sistema de Biblioteca Dra. Cláudia Miranda:woman_health_worker:", text_alignment='center')


## colocando os campos de input

nome = st.text_input("Nome do livro:")

autor = st.text_input("Autor:")

ano = st.number_input("Ano:", value = 0)

edicao = st.number_input("Edição:", value = 0)

editora = st.text_input("Editora:")


if st.button('Adicionar'): ## criando botao adicionar
    dados.insere_dados(nome, autor, ano, edicao, editora) ## do arquivo dados, pego a funcao insere dados
    st.success('Livro Cadastrado!!') ## adiciono uma mensagem de sucesso de cadastro

biblioteca = dados.obter_dados()
st.header("Lista de Livros")
st.table(biblioteca)

df = pd.DataFrame(biblioteca, columns=["id", "nome", "autor", "ano", "edicao","editora"])
csv = df.to_csv(index=False, sep=";", encoding="utf-8-sig")

st.download_button(
    label="Baixar lista",
    data=csv,
    file_name="biblioteca.csv",
    mime="tex/csv"
)