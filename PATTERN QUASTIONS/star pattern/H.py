for i in range(7):
    for j in range(5):
        if i == 3 or  j in (0,4):
            print("*", end=" ")
        else:
            print(" ",end=" ")    
    print()         