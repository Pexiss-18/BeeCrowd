#Meu objetivo neste exec foi de não usar o método .sort() :)
a, b, c = map(int, input().split())
if a > b < c and a > c:
    print(f"{b}\n{c}\n{a}")
elif a > b < c and a < c:
        print(f"{b}\n{a}\n{c}")

elif b > a < c and b > c:
        print(f"{a}\n{c}\n{b}")
elif b > a < c and b < c:
        print(f"{a}\n{b}\n{c}")

elif a > c < b and a > b:
    print(f"{c}\n{b}\n{a}")
elif a > c < b and a < b:
        print(f"{c}\n{a}\n{b}")

print()
print(f"{a}\n{b}\n{c}")