import sys
import os
def add(num1,num2):
    c=num1+num2
    return c

def sub(num1,num2):
    c=num1-num2
    return c 
def mul(a,b):
    return(a*b) 
def div(a,b):
    return(a/b)




num1=float(sys.argv[1])
num2=float(sys.argv[2])
operator=sys.argv[3]


if operator=="add":
    c=add(num1,num2)
    print(c)
elif operator=="sub":
    c=sub(num1,num2)
    print(c)
elif operator=="mul":
    c=mul(num1,num2)
    print(c)
elif operator=="div":
    c=div(num1,num2)
    print(c)
else:
    print("invalid operator")

print(os.getenv("password"))