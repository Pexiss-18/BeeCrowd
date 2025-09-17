valor = float(input())
valor_em_centavos = int(valor * 100)
lista_notas = [100.00, 50.00, 20.00, 10.00, 5.00, 2.00]
lista_moedas = [1.00, 0.50, 0.25, 0.10, 0.05, 0.01]
notas_em_centavos = [10000, 5000, 2000, 1000, 500, 200]
moedas_em_centavos = [100, 50, 25, 10, 5, 1]
cont = 0
print("NOTAS:")
for i in range(len(lista_notas)):
    cont = valor_em_centavos // notas_em_centavos[i]
    valor_em_centavos %= notas_em_centavos[i]
    print(f"{cont} nota(s) de R$ {lista_notas[i]:.2f}")
print("MOEDAS:")
for w in range(len(lista_moedas)):
    cont = valor_em_centavos // moedas_em_centavos[w]
    valor_em_centavos %= moedas_em_centavos[w]
    print(f"{cont} moeda(s) de R$ {lista_moedas[w]:.2f}")
