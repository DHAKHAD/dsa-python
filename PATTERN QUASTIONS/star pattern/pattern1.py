n=8
for i in range(n):
    for j in range(n):
        if  j==1 or i%2==1 and j<=1: # yaha mere i in (1,3,5,7) ko i%2==1 likh hen 
            print("*",end="")
        else:
            print("",end="")
    print() 