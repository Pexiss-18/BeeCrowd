a, dia_inicio = map(str, input().split())
hora_inicio, min_inicio, seg_inicio = map(int, input().split(" : "))
b, dia_fim = map(str, input().split())
hora_fim, min_fim, seg_fim = map(int, input().split(" : "))

dia_inicio = int(dia_inicio)
dia_fim = int(dia_fim)

inicio_em_segundos = (hora_inicio * 60 * 60) + (min_inicio * 60) + seg_inicio
fim_em_segundos = (hora_fim * 60 * 60) + (min_fim * 60) + seg_fim

if inicio_em_segundos > fim_em_segundos:
    total_em_segundos = (fim_em_segundos + 86400) - inicio_em_segundos
else:
    total_em_segundos = inicio_em_segundos - fim_em_segundos

dias_totais = total_em_segundos // 86400
resto = total_em_segundos % 86400

horas_totais = resto // 3600
resto = resto % 3600

min_totais = resto // 60
seg_totais = resto % 60


print(f"{dias_totais} dia(s)")
print(f"{horas_totais} hora(s)")
print(f"{min_totais} minuto(s)")
print(f"{seg_totais} segundo(s)")
