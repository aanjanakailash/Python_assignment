 # Write a Python function to reverses a string if its length is a multiple of 4
strr=input("enter string:")
def reverse():
    if len(strr)%4==0:
        l1=list(strr)
        l1.reverse()
        str1="".join(l1)
        print(str1)
        
        
    else:
        print("reverse cannot possible")


reverse();         
