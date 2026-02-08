n = 7

for i in range(n):
    for j in range(n):

        if ( i in (0,3)  or j ==0) or (j==6 and i <= 3) or (i==j i == n//2):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
