lista = []
soma = 0

for i in range (0,12):
    numero = float(input("Insira um número na lista: "))
    lista.append(numero)
    soma = soma + numero

print("Total anual:",soma)