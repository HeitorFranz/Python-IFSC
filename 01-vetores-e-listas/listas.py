notas = []

for i in range(5):
    nota = float(input("Digite a nota: "))
    notas.append(nota)

soma = 0
for n in notas:
    soma = soma + n

media = soma / len(notas)

print("Notas:", notas)
print("Media:", round(media, 2))
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))


print("Acima da media:")
for n in notas:
    if n > media:
        print(n)
