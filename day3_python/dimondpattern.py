rows=int(input("enter rows"))
for i in range(rows+1):
    print(" "* (rows-i), end=" ")
    for j in range(i):
     print("*", end=" ")
    print()
for i in range(rows,1,-1):
    print(" "* (rows-i+1), end=" ")
    for j in range(i,1,-1):
        print("*", end=" ")
    print()