lista = []
numero = 0

while numero >= 0:
    numero = int(input("Insira um número na lista: "))

    if numero >= 0:
        lista.append(numero)

if len(lista) > 0:
    media = sum(lista) / len(lista)
    print("A lista é:", lista)
    print("A média é:", media)

