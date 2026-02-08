n = 7

for i in range(n):
    for j in range(n):

        if ( i in (0,3)  and j <=4 or j==4) or (j==0 and i <= 3):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
