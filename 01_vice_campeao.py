scores = [2, 3, 6, 6, 5]

# Forma passo a passo
lista_limpa = list(set(scores))

lista_limpa.sort() 

print(lista_limpa[-2])

# Forma Direta
print(sorted(set(scores))[-2])