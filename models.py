from database import conectar


def cadastrar_aluno(aluno):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO alunos (
        nome, ra, telefone, email, cidade,
        area, senioridade, modalidade,
        linkedin, instagram, curriculo,
        projetos, arquivo_projeto, status
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, aluno)

    conn.commit()
    conn.close()


def listar_alunos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    conn.close()
    return alunos


def listar_alunos_aprovados():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alunos WHERE status = 'aprovado'")
    alunos = cursor.fetchall()

    conn.close()
    return alunos


def listar_alunos_pendentes():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alunos WHERE status = 'pendente'")
    alunos = cursor.fetchall()

    conn.close()
    return alunos


def filtrar_alunos(area=None, cidade=None):
    conn = conectar()
    cursor = conn.cursor()

    query = "SELECT * FROM alunos WHERE status = 'aprovado'"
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


def buscar_aluno_por_id(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alunos WHERE id = ?", (id,))
    aluno = cursor.fetchone()

    conn.close()
    return aluno


def atualizar_aluno(dados):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE alunos SET
        nome = ?,
        ra = ?,
        telefone = ?,
        email = ?,
        cidade = ?,
        area = ?,
        senioridade = ?,
        modalidade = ?,
        linkedin = ?,
        instagram = ?,
        curriculo = ?,
        projetos = ?,
        arquivo_projeto = ?
    WHERE id = ?
    """, dados)

    conn.commit()
    conn.close()


def excluir_aluno(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM alunos WHERE id = ?", (id,))

    conn.commit()
    conn.close()


def aprovar_aluno(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE alunos SET status = 'aprovado' WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()


def reprovar_aluno(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM alunos WHERE id = ?", (id,))

    conn.commit()
    conn.close()