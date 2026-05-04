from database import criar_tabela
from models import cadastrar_aluno
from models import listar_alunos

def input_aluno():
    print("=== Cadastro de Aluno ===")

    # Etapa 1
    nome = input("Nome: ")
    ra = input("RA: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    cidade = input("Cidade: ")

    # Etapa 2
    area = input("Área (front, back, data...): ")
    senioridade = input("Senioridade (jr, pleno...): ")
    modalidade = input("Modalidade (home office, presencial...): ")

    # Etapa 3
    linkedin = input("LinkedIn: ")
    instagram = input("Instagram: ")
    curriculo = input("Caminho do currículo: ")

    return (
        nome, ra, telefone, email, cidade,
        area, senioridade, modalidade,
        linkedin, instagram, curriculo
    )

def busca_empresa():
    print("\n=== Busca de Candidatos ===")

    area = input("Área desejada: ")
    cidade = input("Cidade: ")

    resultados = filtrar_alunos(area, cidade)

    for aluno in resultados:
        print("\n---")
        print("Nome:", aluno[1])
        print("Área:", aluno[6])
        print("Cidade:", aluno[5])


from models import filtrar_alunos

def menu():
    criar_tabela()

    while True:
        print("\n1 - Cadastrar aluno")
        print("2 - Sair")
        print("3 - Buscar candidatos")
        print("4 - Listar alunos")

        opcao = input("Escolha: ")

        if opcao == "1":
            aluno = input_aluno()
            cadastrar_aluno(aluno)
            print("Aluno cadastrado!")
        elif opcao == "2":
            break
        elif opcao == "3":
            busca_empresa()
        elif opcao == "4":
            mostrar_alunos()

menu()

def mostrar_alunos():
    alunos = listar_alunos()

    print("\n=== Lista de Alunos ===")

    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    for aluno in alunos:
        print("\n---")
        print("Nome:", aluno[1])
        print("RA:", aluno[2])
        print("Cidade:", aluno[5])
        print("Área:", aluno[6])
        print("Senioridade:", aluno[7])