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
        curriculo TEXT,
        projetos TEXT,
        arquivo_projeto TEXT,
        status TEXT DEFAULT 'pendente'
    )
    """)

    # Bancos antigos
    try:
        cursor.execute(
            "ALTER TABLE alunos ADD COLUMN projetos TEXT"
        )
    except sqlite3.OperationalError:
        pass

    try:
        cursor.execute(
            "ALTER TABLE alunos ADD COLUMN arquivo_projeto TEXT"
        )
    except sqlite3.OperationalError:
        pass

    try:
        cursor.execute(
            "ALTER TABLE alunos ADD COLUMN status TEXT DEFAULT 'pendente'"
        )
    except sqlite3.OperationalError:
        pass

    conn.commit()
    conn.close()