import customtkinter as ctk
import cadastro

janela = ctk.CTk()
janela.title("Cadastro de Alunos")
janela.geometry("500x500")

ctk.CTkLabel(janela, text="Nome").pack()
entrada_nome = ctk.CTkEntry(janela, width=250)
entrada_nome.pack()

ctk.CTkLabel(janela, text="Idade").pack()
entrada_idade = ctk.CTkEntry(janela, width=250)
entrada_idade.pack()

ctk.CTkLabel(janela, text="Matéria preferida").pack()
entrada_materia = ctk.CTkEntry(janela, width=250)
entrada_materia.pack()

mensagem = ctk.CTkLabel(janela, text="")
mensagem.pack(pady=10)

caixa = ctk.CTkTextbox(janela, width=400, height=180)
caixa.pack()


def mostrar_lista():
    caixa.delete("1.0", "end")
    for aluno in cadastro.turma:
        caixa.insert("end", aluno["nome"] + " - " + str(aluno["idade"]) + " - " + aluno["materia_preferida"] + "\n")


def botao_cadastrar():
    texto = cadastro.cadastrar(entrada_nome.get(), entrada_idade.get(), entrada_materia.get())
    mensagem.configure(text=texto)
    mostrar_lista()


def botao_consultar():
    mensagem.configure(text=cadastro.consultar(entrada_nome.get()))


def botao_atualizar():
    texto = cadastro.atualizar(entrada_nome.get(), entrada_idade.get(), entrada_materia.get())
    mensagem.configure(text=texto)
    mostrar_lista()


def botao_excluir():
    mensagem.configure(text=cadastro.excluir(entrada_nome.get()))
    mostrar_lista()


ctk.CTkButton(janela, text="Cadastrar", command=botao_cadastrar).pack(pady=2)
ctk.CTkButton(janela, text="Consultar", command=botao_consultar).pack(pady=2)
ctk.CTkButton(janela, text="Atualizar", command=botao_atualizar).pack(pady=2)
ctk.CTkButton(janela, text="Excluir", command=botao_excluir).pack(pady=2)

mostrar_lista()
janela.mainloop()
