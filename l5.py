n= int(input("n="))
sonlar = []
for i in range(1,n+1):
    son = int(input(f"{i}-son="))
    sonlar.append(son)

juft = 0

for sum in sonlar:
    if sum % 2 == 0:
        juft+=1

print(f"juftlar soni {juft}")