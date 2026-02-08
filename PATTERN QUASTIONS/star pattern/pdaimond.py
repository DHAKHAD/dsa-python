n = int(input("Enter number: "))
for i in range(n-1,0,-1):
    for j in range(n):
        if j < i:
            print(" ", end="")
        else:
            print("* ", end="")
    
        
    print()
for i in range(n):
    for j in range(n):
        if j < i:
            print(" ", end="")
        else:
            print("* ", end="")
    print()        
