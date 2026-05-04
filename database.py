import sqlite3

def conectar():
    return sqlite3.connect("alunos.db")

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alunos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        ra TEXT,
        telefone TEXT,
        email TEXT,
        cidade TEXT,
        area TEXT,
        senioridade TEXT,
        modalidade TEXT,
        linkedin TEXT,
        instagram TEXT,
        curriculo TEXT
    )
    """)

    conn.commit()
    conn.close()