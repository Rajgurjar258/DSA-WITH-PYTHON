n=int(input("Enter a number : "))
def sumOfN(n):
    if n==0:
        return 0
    return n+sumOfN(n-1)
print(sumOfN(n))









"""""
sum=0
def sumOfN(n):
    global sum
    if n==0:
        print(sum)
        return 
    sum+=n
    sumOfN(n-1)
sumOfN(6)
"""