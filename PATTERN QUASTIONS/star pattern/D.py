for i in range(7): #row=i
    for j in range(7):  #col=j
        if (j in (3,6) ) or ((i in (0,6)) and (7>j>0 )):
            print("*",end=" ")
        else:
            print(end="  ")    
    print()        