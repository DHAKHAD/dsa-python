for i in range(7):
    for j in range(5):
        if (i in (0,6) or (j==0)  or (i==3 and j>1) or (j==4 and i>3)) and not ((i in (0,6)) and (j==0)):
            print("*",end=" ")
        else:
            print(" ",end=" ")       
    print()        