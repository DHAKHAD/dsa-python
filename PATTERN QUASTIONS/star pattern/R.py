n = 7

for i in range(n):
    for j in range(n):

        if ( i in (0,3)  and j >=3 or j==3 ) or (j==6 and i <= 3) or (i==j and i >=4):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
