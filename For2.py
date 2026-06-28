a = int(input("A sonini kiriting: "))
b = int(input("B sonini kiriting: "))
count=0
if a<b:
    for i in range(a,b+1):
        print(i,end=" ")
        count+=1
print(f"\nA dan B gacha {count} ta son bor.")
