n= int(input("n="))
sonlar = []
for i in range(1,n+1):
    son = int(input(f"{i}-son="))
    sonlar.append(son)

manfiy = 0

for sum in sonlar:
    if sum < 0:
        manfiy+=sum
        print(manfiy)
    else:
        print("manfiy son yoq")
        break

