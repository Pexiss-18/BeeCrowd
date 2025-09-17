n = int(input())
print(n) 
lista_cedulas = [100, 50, 20, 10, 5, 2, 1]
cont = 0

if 0 < n < 1000000:
    for i in range(len(lista_cedulas)):
        cont = n // lista_cedulas[i]
        n = n % lista_cedulas[i]
        print(f"{cont} nota(s) de R$ {lista_cedulas[i]},00")
else: 
    print("Presentation Error")
