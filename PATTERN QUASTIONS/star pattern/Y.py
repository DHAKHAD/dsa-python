n = 7

for i in range(n):
    for j in range(n):

        if ( j==i or j==n-i-1 ) and i<=n//2 or (j==3 and i in (3,4,5,6)) :
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
