print("_____FE | EX 04_____")

# 4.1 - retângulo 4x10
for i in range(4):
    print("*" * 10)

# 4.2 - triângulo
for i in range(1, 6):
    print("*" * i)

# 4.3 - pirâmide (1, 3, 5, 7, 9 asteriscos)
for i in range(1, 6):
    print(("*" * (2 * i - 1)).center(9))