m, n = map(int, input("").split())
cont = 0

if m > n:
    for n in range(m + 1):
        cont = n + 1
        print(cont)
        soma += cont
else:
    for m in range(n + 1):
        cont = n + 1
        print(cont)
        soma += cont
print(f"Soma = {soma}")
