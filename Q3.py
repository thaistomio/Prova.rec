lista_A = [1, 2, 3, 4, 5]
lista_B = [4, 5, 6, 7, 8]

comuns = []
for item_de_A in lista_A:
    if item_de_A in lista_B:
        if item_de_A not in comuns:
            comuns.append(item_de_A)

print(comuns)  # saída: [3]