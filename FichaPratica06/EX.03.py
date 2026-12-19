tradutor = {
    "dog": "cachorro",
    "cat": "gato",
    "house": "casa",
    "car": "carro"
}

while True:
    v = input("\nPalavra em inglês para traduzir (0 para sair): ")

    if v == "0":
        break

    if v in tradutor:
        print(f"Tradução em PT: {tradutor[v]}")
    else:
        print("Tradução em PT não reconhecida")

