import sqlite3

### este file é para colocar as funcoes que vao ser usadas no app form

# 1- Conectar no BD
### criar uma conexao e um DB, esta parte é importante para abrir o streamlit
def conecta_bd():
    conexao = sqlite3.connect('biblioteca.db') ## esse é o nome do DB
    ## cria a tabela se ainda nao existir
    conexao.execute(
    """
        CREATE TABLE IF NOT EXISTS biblioteca(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            autor TEXT,
            ano INTEGER,
            edicao INTEGER,
            editora TEXT
        )
    """
    )
    return conexao

# 2- Inserir Dados
## aqui é uma funcao de inserir os dados, os dados enter parentesis sao a quantidade de variaveis que teré 
def insere_dados(nome, autor, ano, edicao, editora):
    conexao = conecta_bd()
    cursor = conexao.cursor()
    cursor.execute( 
    """
        INSERT INTO biblioteca(nome, autor, ano, edicao, editora)
        VALUES (?, ?, ?, ?, ?)
    """, (nome, autor, ano, edicao, editora)
    )
    conexao.commit()
    conexao.close()
    
# 3 - Listagem de Dados
def obter_dados():
    conexao = conecta_bd()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM biblioteca")
    dados = cursor.fetchall()
    conexao.close()
    return dados