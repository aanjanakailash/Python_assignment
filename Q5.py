#) Write a Python program to get the Factorial number of given numbers. 
num = int(input("Enter a number: "))

fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial is:", fact)
