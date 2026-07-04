n = int(input("n="))
sonlar = []
for i in range(1,n+1):
    son=int(input(f"{i}-son ="))
    sonlar.append(son)


min = sonlar[0]

for son in sonlar:
    if son < min:
        min = son


print(f"kichkinasi {min}")
 