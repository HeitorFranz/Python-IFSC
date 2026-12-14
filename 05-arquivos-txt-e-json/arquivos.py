import json


arquivo = open("nomes.txt", "w")
arquivo.write("Ana\n")
arquivo.write("Bruno\n")
arquivo.write("Carla\n")
arquivo.close()

arquivo = open("nomes.txt", "r")
for linha in arquivo:
    print(linha.strip())
arquivo.close()


turma = [
    {"nome": "Ana", "idade": 16, "materia_preferida": "Programacao"},
    {"nome": "Bruno", "idade": 17, "materia_preferida": "Matematica"}
]

with open("turma.json", "w") as f:
    json.dump(turma, f, indent=4)

with open("turma.json", "r") as f:
    dados = json.load(f)

for aluno in dados:
    print(aluno["nome"], "-", aluno["materia_preferida"])
