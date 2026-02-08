n = 7

for i in range(n):
    for j in range(n):

        if ( j==i-3 or j==n-i+2 ) :
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
