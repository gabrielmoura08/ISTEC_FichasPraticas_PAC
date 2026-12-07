lista = []

for i in range(0, 10):
    numero = int(input("Insira um número na lista: "))
    lista.append(numero)

n1 = int(input("Digite o numero que quer verificar: "))

if n1 in lista:
    print("O numero existe na lista")
else:
    print("O numero nao existe na lista")
