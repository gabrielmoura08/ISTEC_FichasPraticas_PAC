lista1 = []

for i in range(0,8):
    numero1 = int(input('Digite um numero: '))
    lista1.append(numero1)

lista2 = []

for y in range(0,8):
    numero2 = int(input('Digite um numero: '))
    lista2.append(numero2)

lista3 = []

for x in range(0,8):
    if lista1[x] in lista2:
        if lista1[x] not in lista3:
            lista3.append(lista1[x])

print("Numeros iguais:", lista3)
