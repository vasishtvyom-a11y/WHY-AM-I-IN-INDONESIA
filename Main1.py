def pali (r):
    e=len (r)-1
    s=0
    while s<e:
        if r[s]!=r[e]:
            return False
        s+=1
        e-=1
        return True
r=(1,2,3,2,3)
if(pali(r)):
    print("tuple is a palindrome")
else:
    print("tuple is not palindrome")
