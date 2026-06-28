a = int(input("A sonini kiriting: "))
b = int(input("B sonini kiriting: "))
yigindi=0
if b>a:
    for son in range(a,b+1):
        print(son, end=" ")

    print("\nShu sonlar kvadratlari:")

    for son in range(a,b+1):
        print(son**2, end=" ")
        yigindi+=son**2

    print(f"\nBu sonlar kvadratlari yig'indisi: {yigindi}")