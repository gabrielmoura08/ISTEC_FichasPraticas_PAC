lista = []

for i in range (0,10):
    numero = int(input("Insira um número na lista: "))
    lista.append(numero)
    lista.sort(reverse= True)

print(lista[9])



lista = []

for i in range (0,10):
    numero = int(input("Insira um número na lista: "))
    lista.append(numero)

cont = lista[0]

for i in range(0,10):
    if lista[i] < cont:
        cont = lista[i]

print("O menor número é:",cont)