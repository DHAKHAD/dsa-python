for i in range(7): #row=i
    for j in range(5):  #col=j
        if ((j == 0 or j== 4) and i!=0) or ((i==0 or i==3) ):
            print("*",end=" ")
        else:
            print(end="  ")    
    print()        