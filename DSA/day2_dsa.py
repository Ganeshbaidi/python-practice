def is_anagram(s, t):
    # TODO: return True if t is an anagram of s
    if len(s) != len(t):
        return False
    count={}
    for i in s:
        if i in count:
            count[i]+=1
        else:
            count[i]=1

    for i in t:
        if i not in count or count[i]==0:
            return False
        else:
            count[i]-=1
    return True
   

print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
print(is_anagram("aacc", "ccac"))        # False


def contains_duplicate(nums):
    # TODO: use a set
    return len(nums)!=len(set(nums))
    

print(contains_duplicate([1,2,3,1]))  # True
print(contains_duplicate([1,2,3,4]))  # False
print(contains_duplicate([1,1,1,3]))  # True