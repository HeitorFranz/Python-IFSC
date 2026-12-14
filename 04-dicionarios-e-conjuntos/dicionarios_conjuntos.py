aluno = {
    "nome": "Heitor",
    "idade": 17,
    "materia_preferida": "Programacao"
}

print(aluno["nome"])

aluno["idade"] = 18
aluno["curso"] = "TDS"

for chave in aluno:
    print(chave, ":", aluno[chave])


materias = ["Programacao", "Matematica", "Programacao", "Historia", "Matematica"]
print(set(materias))

turma_a = {"Ana", "Bruno", "Carla"}
turma_b = {"Bruno", "Daniel", "Carla"}
print("Nas duas:", turma_a & turma_b)
print("Todos:", turma_a | turma_b)
print("So na A:", turma_a - turma_b)
