a = int(input("A sonini kiriting: "))
b = int(input("B sonini kiriting: "))
yigindi=0
if b>a:
    for son in range(a,b+1):
        print(son, end=" ")
        yigindi+=son
    print(f"\nBu sonlar yigindisi: {yigindi}")