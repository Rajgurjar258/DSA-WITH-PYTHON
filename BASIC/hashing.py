d={}
def freq(nums):
    n=len(nums)
    for i in range(n):
        if nums[i] in d:
            d[nums[i]]+=1
        else:
            d[nums[i]]=1
    return d

x=[1,45,3,5,8,5,1,32,4,6,9,3,7,6,2,]
print(freq(x))