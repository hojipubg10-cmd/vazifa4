son=int(input("son kiriting"))
sonlar=([1,2,3,4,5])
print("asil sonlar ",sonlar)

qator = 0
for a in sonlar:
    qator +=1
    if a == son:
        sonlar.remove(son)

print("o'zgartirilgan sonlar ",sonlar)