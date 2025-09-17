hora_inicio, hora_fim = map(int, input().split())
if hora_inicio > hora_fim:
    horas_total = hora_fim - (hora_inicio - 24)
    print(f"O JOGO DUROU {horas_total} HORA(S)")
elif hora_inicio == hora_fim:
    print("O JOGO DUROU 24 HORA(S)")
else:
    horas_total = hora_fim - hora_inicio
    print(f"O JOGO DUROU {horas_total} HORA(S)")