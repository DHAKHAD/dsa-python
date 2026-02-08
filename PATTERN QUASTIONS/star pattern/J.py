n = 8
for i in range(n):
    for j in range(n):
        if ( (i ==5 or i==6 ) and ( j <=0) or (i==7 and ( j <=4)) or (i==0 and j >=3)  or  j==5) and not ((i in (0, n-1)) and (j in (0, n-1))) :
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()            