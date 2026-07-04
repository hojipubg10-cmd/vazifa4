sonlar = (1,2,3,4,5,6,7,8,9,10)
son = int(input("qidiruvdagi sonizi kiritin  "))
yoq = False
for i in sonlar:
    if i == son:
        yoq = True
if yoq: 
 print("son bor")
else:
   print("son yu")


