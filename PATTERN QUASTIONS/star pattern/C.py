for i in range(7): #row=i
    for j in range(7):  #col=j
        if (j == 0  )or(j==5 and (i in (1,5))) or ((i in (0,6)) and (0<j<5 )):
            print("*",end=" ")
        else:
            print(end="  ")    
    print()        