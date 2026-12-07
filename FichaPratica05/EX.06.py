lista = []

for i in range(0, 10):
    numero = int(input("Escreve um número: "))
    lista.append(numero)

cont = 0

for i in range(0, len(lista) - 1):
    if lista[i] < lista[i + 1]:
        cont = cont + 1

if cont == len(lista) - 1:
    print("A lista está por ordem crescente")
else:
    print("A lista não está por ordem crescente")