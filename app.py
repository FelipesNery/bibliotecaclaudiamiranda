import streamlit as st
import dados

st.title("Sistema de Biblioteca Berenice")


## colocando os campos de input

nome = st.text_input("Nome do livro:")

autor = st.text_input("Autor:")

ano = st.number_input("Ano:", value = 0)

editora = st.text_input("Editora:")


if st.button('Adicionar'): ## criando botao adicionar
    dados.insere_dados(nome, autor, ano, editora) ## do arquivo dados, pego a funcao insere dados
    st.success('Livro Cadastrado!!') ## adiciono uma mensagem de sucesso de cadastro

biblioteca = dados.obter_dados()
st.header("Lista de Livros")
st.table(biblioteca)
