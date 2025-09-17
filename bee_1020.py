entrada_dias = int(input())
anos = entrada_dias // 365
meses = (entrada_dias % 365) // 30
dias = (entrada_dias % 365) % 30

print(f"{anos} ano(s)")
print(f"{meses} mes(es)")
print(f"{dias} dia(s)")
