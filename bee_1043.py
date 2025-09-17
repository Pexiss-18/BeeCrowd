a, b, c = map(float, input().split())
perimetro_triangulo = a + b + c
areaTrapezio =  ((a + b) * c) / 2
if abs(b - c) < a < b + c or abs(a - c) < b < a + c or abs(a - b) < c < a + b:
    print(f"Perimetro = {perimetro_triangulo:.1f}")
else:
    print(f"Area = {areaTrapezio:.1f}")