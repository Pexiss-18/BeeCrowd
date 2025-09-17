n = int(input())
dic_cobaias = {}

for i in range(n):
    num_cobaias, tipo_cobaias = input().split()
    num_cobaias = int(num_cobaias)
    if tipo_cobaias in dic_cobaias:
        dic_cobaias[tipo_cobaias] += num_cobaias
    else:
        dic_cobaias[tipo_cobaias] = num_cobaias

total_cobaias = dic_cobaias.get('C', 0) + dic_cobaias.get('R', 0) + dic_cobaias.get('S', 0)
percentual_coelhos = (dic_cobaias['C'] * 100) / total_cobaias
percentual_ratos = (dic_cobaias['R'] * 100) / total_cobaias
percentual_sapos = (dic_cobaias['S'] * 100) / total_cobaias

print(f"Total: {total_cobaias}")
print(f"Total de coelhos: {dic_cobaias['C']}")
print(f"Total de ratos: {dic_cobaias['R']}")
print(f"Total de sapos: {dic_cobaias['S']}")
print(f"Percentual de coelhos: {percentual_coelhos:.2f}%")
print(f"Percentual de ratos: {percentual_ratos:.2f}%")
print(f"Percentual de sapos: {percentual_sapos:.2f}%")