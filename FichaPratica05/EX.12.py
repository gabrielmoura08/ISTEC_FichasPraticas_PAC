lista = []

numero = int(input("Insira quantos elementos qquer no Array: "))
for i in range(0, numero):
    numero1 = int(input("Insira um número no Array: "))
    lista.append(numero1)
numero2 = int(input("Valor a remover: "))
print(lista)
lista.remove(numero2)

print("Lista: ", lista)
