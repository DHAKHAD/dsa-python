for i in range(8):
    for j in range(5):
        if i in (0,7) or j==3:
            print("*",end="  ")
        else:
            print(" ",end=" ")
    print()            