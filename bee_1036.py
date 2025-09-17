import math

a, b, c = map(float, input().split())
delta = (b**2) - 4*a*c
if delta < 0 or a == 0:
    print("Impossivel calcular")
else:
    primeira_raiz = (-b + math.sqrt(delta)) / (2*a)
    segunda_raiz =  (-b - math.sqrt(delta)) / (2*a)
    print(f"R1 = {primeira_raiz:.5f}")
    print(f"R2 = {segunda_raiz:.5f}")