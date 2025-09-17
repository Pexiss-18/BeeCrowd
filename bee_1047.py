hora_inicial, minuto_inicial, hora_final, minuto_final = map(int, input().split())
if hora_inicial > hora_final:
    horas_total = (hora_final - (hora_inicial - 24)) 
elif hora_inicial == hora_final and minuto_inicial == minuto_final:
    horas_total = 24
else:
    horas_total = (hora_final - hora_inicial) 



if minuto_inicial > minuto_final:
    min_total =  (minuto_final + 60) - minuto_inicial
else:
    min_total =   minuto_final - minuto_inicial


print(f"O JOGO DUROU {horas_total} HORA(S) E {min_total} MINUTO(S)")