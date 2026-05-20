 #Write a Python program to get the Fibonacci series of given range. 
n = int(input("Enter range: "))
a = 0
b = 1
print("Fibonacci Series:")
for i in range(n):
    print(a, end=" ")
    
    c = a + b
    a = b
    b = c