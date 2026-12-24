hash_map={}
nums=[1,1,1,1,2,3,4,5,6,7,8,5,6,7,8,91]
n=len(nums)
for i in range(n):
    hash_map[nums[i]]=hash_map.get(nums[i],0)+1
    
print(hash_map)