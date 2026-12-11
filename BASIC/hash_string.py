s="asdfghjklnbvcxdfiuytresdfjkjhgfdxcvbnhgfdxcvbsdfghjeaxcfvgbhn"
q=["d","a","s","f","y"]
hash_list=[0]*26
for ch  in s:
    asc=ord(ch)
    index=asc-97
    hash_list[index]+=1

for ch in q:
        asc=ord(ch)
        index=asc-97
        print(hash_list[index])