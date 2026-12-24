n=[1,2,7,8,9,5,5,7845,454,52,5,41,520,480,52,7,5]
def RevArray(nums,l,r):
    if l>=r:
        return
    nums[l],nums[r]=nums[r],nums[l]
    RevArray(nums,l+1,r-1)
RevArray(n,0,len(n)-1)
print("ARRAY AFTER REVERSE ",n)