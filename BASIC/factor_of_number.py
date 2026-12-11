from math import sqrt 
result =[]
n=int(input("ENTER A NUMBER : "))
for i in range (1,int(sqrt(n))+1):
    if n%i==0:
        result.append(i)
        if n//i!=i:
            result.append(n//i)
print(result)




def is_prime(n: int) -> bool:
    if n < 2:                              # 0 and 1 are not prime
        return False
    for i in range(2, int(n ** 0.5) + 1):  # only test up to the square root
        if n % i == 0:
            return False
    return True

for n in [1, 2, 15, 29, 97]:
    print(n, is_prime(n))