n=int(input("n="))
sonlar = []
for i in range(1,n+1):
    son = int(input(f"{i}-son="))
    sonlar.append(son)

sum = 0

for a in sonlar:
    sum+=a

print(f"yegindi{sum}")