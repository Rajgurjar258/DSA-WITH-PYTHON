n=[5,3,2,3,2,2,1,5,7,2,9,10]
m=[10,111,9,5,67,2]
#print the count of each  element in the m,how many times it appear on n list 
hash_list=[0]*11
for num in n:
    hash_list[num]+=1
    
for num in m:
    if num<1 or num>10:
        print(0)
    else:
        print(hash_list[num])