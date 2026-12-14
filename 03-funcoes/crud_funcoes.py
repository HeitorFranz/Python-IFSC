alunos = []


def cadastrar(nome):
    if nome in alunos:
        print("Esse aluno ja esta cadastrado")
    else:
        alunos.append(nome)
        print("Aluno cadastrado!")


def consultar(nome):
    if nome in alunos:
        print(nome, "esta cadastrado")
    else:
        print("Aluno nao encontrado")


def atualizar(nome, novo_nome):
    if nome in alunos:
        posicao = alunos.index(nome)
        alunos[posicao] = novo_nome
        print("Nome alterado!")
    else:
        print("Aluno nao encontrado")


def excluir(nome):
    if nome in alunos:
        alunos.remove(nome)
        print("Aluno excluido!")
    else:
        print("Aluno nao encontrado")


def listar():
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado")
    for aluno in alunos:
        print("-", aluno)


opcao = ""
while opcao != "0":
    print()
    print("1 - Cadastrar")
    print("2 - Consultar")
    print("3 - Atualizar")
    print("4 - Excluir")
    print("5 - Listar")
    print("0 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar(input("Nome: "))
    elif opcao == "2":
        consultar(input("Nome: "))
    elif opcao == "3":
        nome = input("Nome atual: ")
        novo = input("Novo nome: ")
        atualizar(nome, novo)
    elif opcao == "4":
        excluir(input("Nome: "))
    elif opcao == "5":
        listar()
    elif opcao != "0":
        print("Opcao invalida")
