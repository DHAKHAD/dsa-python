row=5
col= 2*row-1
for i in range(row):
    for j in range(col):
        if  (j == row-i-1) or (j == row + i - 1) or (i== row//2 and j>= row-i-1 and j<= row+i-1):
            print("*",end="") 
        else:
            print(" ",end="")      
    print()            