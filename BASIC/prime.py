n=int(input("ENTER A number :"))
from math import sqrt 
result =True
def check_prime(x):
    global result

    for i in range(2,int(sqrt(x))+1):
        if x%i==0:
            result=False 
            return
check_prime(n)
print(result)