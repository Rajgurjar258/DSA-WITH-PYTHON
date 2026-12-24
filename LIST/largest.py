def largestElement(arr: []) -> int:
    max_num = arr[0]
    
    for num in arr:
        if num > max_num:
            max_num = num
    
    return max_num
l=list(input("ENTER A LIST:"))
print(largestElement(l))