#n = int(input("enter the number : "))
#
#for i in range(0,n):
#    for j in range(0,n-i-1):
#        print(end=' ')
#    for j in range(0,i+1):  # if we do like 2*i+1 to  odd number wala pyramid aayega
#        print("*",end=" ")
#    print()        


n = int(input("Enter number: "))

for i in range(n-1,0,-1):
    for j in range(n):
        if j < i:
            print(" ", end="")
        else:
            print("* ", end="")
    print()
