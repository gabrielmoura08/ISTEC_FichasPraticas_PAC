print("_____FE | EX 05_____")

# 5.1 - número repetido com espaços
for i in range(1, 5):
    print(" ".join([str(i)] * i))
print("...")

# 5.2 - pirâmide de números (1, 3, 5, 7, 9 repetições)
for i in range(1, 6):
    print((str(i) * (2 * i - 1)).center(9))

# 5.3 - pirâmide com contagem decrescente e crescente
for i in range(1, 6):
    esquerda = "".join(str(n) for n in range(i, 0, -1))   # i...1
    direita = "".join(str(n) for n in range(2, i + 1))    # 2...i
    print((esquerda + direita).center(9))