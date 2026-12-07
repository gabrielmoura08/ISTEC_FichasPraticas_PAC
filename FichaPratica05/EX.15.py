lista = []
pares = []
impares = []

for i in range(0, 15):
    numero = int(input("Digite um numero: "))
    lista.append(numero)

for i in range(0, len(lista)):
    if lista[i] % 2 == 0:
        pares.append(lista[i])
    else:
        impares.append(lista[i])

print("Lista inicial:", lista)
print("Numeros pares:", pares)
print("Numeros impares:", impares)
