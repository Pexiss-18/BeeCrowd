lista = []

for i in range(101):
    n = int(input())
    lista.append(n)

maior_num = max(lista)
indice_maior = lista.index(maior_num)

print(maior_num)
print(indice_maior)