tempo_segundos = int(input())
tempo_horas = 0.0
tempo_min = 0.0

if tempo_segundos // 3600 >= 1:
    tempo_horas = tempo_segundos // 3600
    tempo_min = int(((tempo_segundos / 3600) - (tempo_segundos // 3600)) * 60)
    tempo_segundos = round(((((tempo_segundos / 3600) - (tempo_segundos // 3600)) * 60) - tempo_min) * 60)
else:
    tempo_min = tempo_segundos // 60
    tempo_segundos = tempo_segundos % 60

print(f"{int(tempo_horas)}:{tempo_min}:{tempo_segundos}")