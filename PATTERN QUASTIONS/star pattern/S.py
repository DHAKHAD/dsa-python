n = 7

for i in range(n):
    for j in range(n):

        if (
            (i == 0 and 1 <= j <= n-2) or            # top curve       yese bhi likh sakte he (j in (1,n-1)) ya (and j in (1,2,3,4,5))
            (i == n//2 and 1 <= j <= n-2) or         # middle curve
            (i == n-1 and 1 <= j <= n-2) or          # bottom curve
            (j == 0 and 1 <= i < n//2) or            # upper left curve
            (j == n-1 and n//2 < i < n-1)            # lower right curve
           ):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
