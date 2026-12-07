lista = []

numero = int(input("Insira quantos elementos qquer no Array: "))
for i in range(0, numero):
    numero1 = int(input("Insira um número no Array: "))
    lista.append(numero1)

numero2 = int(input("Posição na lista: "))
numero3 = int(input("Número : "))
print(lista)
lista.insert(numero2,numero3)

print("Lista: ", lista)
