import json
import os

turma = []


def carregar():
    if os.path.exists("turma.json"):
        with open("turma.json", "r", encoding="utf-8") as f:
            dados = json.load(f)
            for aluno in dados:
                turma.append(aluno)


def salvar():
    with open("turma.json", "w", encoding="utf-8") as f:
        json.dump(turma, f, indent=4, ensure_ascii=False)


def buscar(nome):
    for aluno in turma:
        if aluno["nome"].lower() == nome.lower():
            return aluno
    return None


def cadastrar(nome, idade, materia_preferida):
    if nome == "":
        return "[ERRO] Digite o nome do aluno."
    if buscar(nome) != None:
        return "[AVISO] O aluno " + nome + " já está cadastrado."
    if not idade.isdigit():
        return "[ERRO] A idade precisa ser um número inteiro."

    registro = {
        "nome": nome,
        "idade": int(idade),
        "materia_preferida": materia_preferida,
    }
    turma.append(registro)
    salvar()
    return "[OK] O aluno " + nome + " foi cadastrado."


def consultar(nome):
    aluno = buscar(nome)
    if aluno == None:
        return "[AVISO] O aluno " + nome + " não está cadastrado."
    return "Nome: " + aluno["nome"] + " | Idade: " + str(aluno["idade"]) + " | Matéria: " + aluno["materia_preferida"]


def atualizar(nome, idade, materia_preferida):
    aluno = buscar(nome)
    if aluno == None:
        return "[AVISO] O aluno " + nome + " não está cadastrado."
    if idade != "":
        if not idade.isdigit():
            return "[ERRO] A idade precisa ser um número inteiro."
        aluno["idade"] = int(idade)
    if materia_preferida != "":
        aluno["materia_preferida"] = materia_preferida
    salvar()
    return "[OK] Aluno atualizado."


def excluir(nome):
    aluno = buscar(nome)
    if aluno == None:
        return "[AVISO] O aluno " + nome + " não está cadastrado."
    turma.remove(aluno)
    salvar()
    return "[OK] O aluno " + aluno["nome"] + " foi excluído."


carregar()
