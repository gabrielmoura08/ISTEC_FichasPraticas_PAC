notas = {
    "João": [8, 7, 9],
    "Maria": [16, 18, 19],
    "Ana": [18, 19, 20],
}

v = input("Escreva o nome do aluno: ")

if v in notas:
    v2 = sum(notas[v]) / len(notas)
    print(" Média: ", round(v2, round(1)))
else:
    print("Aluno não encontrado")