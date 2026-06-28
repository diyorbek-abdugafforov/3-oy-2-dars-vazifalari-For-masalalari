a = int(input("A sonini kiriting: "))
b = int(input("B sonini kiriting: "))
kupaytma=1
if b>a:
    for son in range(a,b+1):
        print(son, end=" ")
        kupaytma*=son
    print(f"\nBu sonlar ko'paytmasi: {kupaytma}")