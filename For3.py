a = int(input("A sonini kiriting: "))
b = int(input("B sonini kiriting: "))
sanoq=0
if b>a:
    for son in range(b-1,a,-1):
        print(son, end=" ")
        sanoq+=1
    print(f"\n{b} dan {a} gacha {sanoq} ta son bor")