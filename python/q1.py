


def palindrome(i):
    left=0
    right=len(i)-1
    while left<right:
        if i[left] != i[right]:
            return False
        left +=1
        right -=1
    
    return True


print(palindrome("dod"))