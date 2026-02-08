n = 7

for i in range(n):
    for j in range(n):

        if ( i in (0,6) or i+j ==n-1 ):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
