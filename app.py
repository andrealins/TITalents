from flask import Flask, render_template, request, redirect, send_from_directory, session
from werkzeug.utils import secure_filename
import os

from database import criar_tabela
from models import (
    cadastrar_aluno,
    listar_alunos_aprovados,
    listar_alunos_pendentes,
    filtrar_alunos,
    buscar_aluno_por_id,
    atualizar_aluno,
    excluir_aluno,
    aprovar_aluno,
    reprovar_aluno
)

app = Flask(__name__)
app.secret_key = "titalents_admin"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

criar_tabela()


def admin_logado():
    return session.get("admin") == True


@app.route("/")
def home():
    alunos = listar_alunos_aprovados()
    return render_template("index.html", alunos=alunos)


@app.route("/cadastrar", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        curriculo = request.files.get("curriculo")
        arquivo_projeto = request.files.get("arquivo_projeto")

        nome_curriculo = ""
        nome_arquivo_projeto = ""

        if curriculo and curriculo.filename != "":
            nome_curriculo = secure_filename(curriculo.filename)
            curriculo.save(os.path.join(app.config["UPLOAD_FOLDER"], nome_curriculo))

        if arquivo_projeto and arquivo_projeto.filename != "":
            nome_arquivo_projeto = secure_filename(arquivo_projeto.filename)
            arquivo_projeto.save(os.path.join(app.config["UPLOAD_FOLDER"], nome_arquivo_projeto))

        dados = (
            request.form["nome"],
            request.form["ra"],
            request.form["telefone"],
            request.form["email"],
            request.form["cidade"],
            request.form["area"],
            request.form["senioridade"],
            request.form["modalidade"],
            request.form["linkedin"],
            request.form["instagram"],
            nome_curriculo,
            request.form["projetos"],
            nome_arquivo_projeto,
            "pendente"
        )

        cadastrar_aluno(dados)
        return redirect("/")

    return render_template("cadastrar.html")


@app.route("/buscar", methods=["GET"])
def buscar():
    area = request.args.get("area")
    cidade = request.args.get("cidade")

    alunos = filtrar_alunos(area, cidade)
    return render_template("index.html", alunos=alunos)


@app.route("/perfil/<int:id>")
def perfil(id):
    aluno = buscar_aluno_por_id(id)
    return render_template("perfil.html", aluno=aluno)


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        senha = request.form["senha"]

        if senha == "1234":
            session["admin"] = True
            return redirect("/admin")

        return render_template("login_admin.html", erro="Senha incorreta")

    return render_template("login_admin.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    if not admin_logado():
        return redirect("/admin/login")

    aluno = buscar_aluno_por_id(id)

    if request.method == "POST":
        dados = (
            request.form["nome"],
            request.form["ra"],
            request.form["telefone"],
            request.form["email"],
            request.form["cidade"],
            request.form["area"],
            request.form["senioridade"],
            request.form["modalidade"],
            request.form["linkedin"],
            request.form["instagram"],
            request.form["curriculo"],
            request.form["projetos"],
            request.form["arquivo_projeto"],
            id
        )

        atualizar_aluno(dados)
        return redirect("/admin/alunos")

    return render_template("editar.html", aluno=aluno)


@app.route("/excluir/<int:id>")
def excluir(id):
    if not admin_logado():
        return redirect("/admin/login")

    excluir_aluno(id)
    return redirect("/admin/alunos")


@app.route("/admin")
def admin():
    if not admin_logado():
        return redirect("/admin/login")

    alunos = listar_alunos_pendentes()
    return render_template("admin.html", alunos=alunos)


@app.route("/admin/alunos")
def admin_alunos():
    if not admin_logado():
        return redirect("/admin/login")

    alunos = listar_alunos_aprovados()
    return render_template("admin_alunos.html", alunos=alunos)


@app.route("/admin/aprovar/<int:id>")
def admin_aprovar(id):
    if not admin_logado():
        return redirect("/admin/login")

    aprovar_aluno(id)
    return redirect("/admin")


@app.route("/admin/reprovar/<int:id>")
def admin_reprovar(id):
    if not admin_logado():
        return redirect("/admin/login")

    reprovar_aluno(id)
    return redirect("/admin")


@app.route("/uploads/<nome_arquivo>")
def uploads(nome_arquivo):
    return send_from_directory(app.config["UPLOAD_FOLDER"], nome_arquivo)


if __name__ == "__main__":
    app.run(debug=True)