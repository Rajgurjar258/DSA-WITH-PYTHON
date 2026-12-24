s=input("ENTER A STRING : ")

def checkpalindrome(s,l,r):
    if l>=r:
        return True
    if s[l]!=s[r]:
        return False
    return checkpalindrome(s,l+1,r-1)

print(checkpalindrome(s,0,len(s)-1))
