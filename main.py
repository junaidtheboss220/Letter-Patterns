"""Enter the number of rows: 
4
The character pattern 
A 
B C 
D E F 
G H I J"""


n = int(input("How many rows of letters do you want?"))
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i in range(n):
    
    for j in range(-1,i) :
        print (f"{letters[i]} ", end="")
    print()