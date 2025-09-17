salario_atual = float(input())
if salario_atual <= 400.00:
    percentual = '15 %'
    reajuste = salario_atual * 0.15
    novo_salario = salario_atual + reajuste
elif 400.01 <= salario_atual <= 800.00:
    percentual = '12 %'
    reajuste = salario_atual * 0.12
    novo_salario = salario_atual + reajuste
elif 800.01 <= salario_atual <= 1200.00:
    percentual = '10 %'
    reajuste = salario_atual * 0.10
    novo_salario = salario_atual + reajuste
elif 1200.01 <= salario_atual <= 2000.00:
    percentual = '7 %'
    reajuste = salario_atual * 0.07
    novo_salario = salario_atual + reajuste
else:
    percentual = '4 %'
    reajuste = salario_atual * 0.04
    novo_salario = salario_atual + reajuste

print(f"Novo salario: {novo_salario:.2f}")
print(f"Reajuste ganho: {reajuste:.2f}")
print(f"Em percentual: {percentual}")
