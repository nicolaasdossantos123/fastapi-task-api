import sqlite3

conexao = sqlite3.connect("tarefas.db", check_same_thread=False)
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    concluida INTEGER
)
""")

conexao.commit()
