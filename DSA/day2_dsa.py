def is_anagram(s, t):
    # TODO: return True if t is an anagram of s
    if len(s) != len(t):
        return False
    s=sorted(s)
    t=sorted(t)
    for i in range(0,len(s)):
        if s[i]!=t[i]:
            return False

    return True
    

print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
print(is_anagram("aacc", "ccac"))        # False