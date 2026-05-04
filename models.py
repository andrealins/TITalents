from database import conectar

def cadastrar_aluno(aluno):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO alunos (
        nome, ra, telefone, email, cidade,
        area, senioridade, modalidade,
        linkedin, instagram, curriculo
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, aluno)

    conn.commit()
    conn.close()

def filtrar_alunos(area=None, cidade=None):
    conn = conectar()
    cursor = conn.cursor()

    query = "SELECT * FROM alunos WHERE 1=1"
    params = []

    if area:
        query += " AND area = ?"
        params.append(area)

    if cidade:
        query += " AND cidade = ?"
        params.append(cidade)

    cursor.execute(query, params)
    resultados = cursor.fetchall()

    conn.close()
    return resultados

def buscar_aluno(nome):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM alunos
    WHERE nome LIKE ?
    """, (f"%{nome}%",))

    resultados = cursor.fetchall()

    conn.close()
    return resultados

def listar_alunos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    conn.close()
    return alunos