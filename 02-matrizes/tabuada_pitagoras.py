tabuada = []

for i in range(1, 11):
    linha = []
    for j in range(1, 11):
        linha.append(i * j)
    tabuada.append(linha)


for linha in tabuada:
    for valor in linha:
        print(valor, end="\t")
    print()


soma = 0
for i in range(10):
    soma = soma + tabuada[i][i]
print("Soma da diagonal:", soma)
