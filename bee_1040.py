n1, n2, n3, n4 = map(float, input().split())
media_inicial = ((n1*2) + (n2*3) + (n3*4) + n4) / (2+3+4+1)
print(f"Media: {media_inicial:.1f}")

if media_inicial >= 7.0:
    print("Aluno aprovado")
elif media_inicial < 5.0:
    print("Aluno reprovado")
else: 
    print("Aluno em exame")
    nota_exame = float(input())
    print(f"Nota do exame {nota_exame}")
    media_exame_final = (nota_exame + media_inicial) / 2
    if media_exame_final >= 5.0:
        print("Aluno aprovado")
        print(f"Media final: {media_exame_final:.1f}")
    elif media_exame_final <= 4.9:
        print("Aluno reprovado")
        print(f"Media final: {media_exame_final:.1f}")