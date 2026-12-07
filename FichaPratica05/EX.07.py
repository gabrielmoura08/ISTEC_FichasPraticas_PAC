lista = []

for i in range(0, 10):
    numero = int(input("Insira um número na lista: "))
    lista.append(numero)

par = 0
maior_par = 0

for i in range(0, 10):
    if lista[i] % 2 == 0:
        if par == 0 or lista[i] > maior_par:
            maior_par = lista[i]
        par = par + 1

if par == 0:
    print("Não foi inserido nenhum número par.")
else:
    print("O maior número par é:", maior_par)

        