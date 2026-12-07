lista = []

for i in range(0, 10):
    numero = int(input("Insira um número na lista: "))
    lista.append(numero)
n1 = int(input("Insira o número que quer pesquisar: "))

for i in range (0, 10):

    if lista[i] == n1:
        print("Aparece neste array")
