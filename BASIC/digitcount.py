n=int(input("ENTER A NUMBER :"))
num=n
count=0
while num>0:
    count+=1
    num=num//10
print(count)

#ANOTHER METHOD 
from math import * 
def count_digit(num):
    return int(log10(num)+1)
print(count_digit(158912))