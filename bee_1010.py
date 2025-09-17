peca1 = input("").split()
peca2 = input("").split()

cod1 = int(peca1[0])
num1 = int(peca1[1])
valor1 = float(peca1[2])
cod2 = int(peca2[0])
num2 = int(peca2[1])
valor2 = float(peca2[2])

valor_total = (num1 * valor1) + (num2 * valor2)
print(f"VALOR A PAGAR: R$ {valor_total:.2f}")
