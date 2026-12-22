def count_even(nums):
    # TODO: return how many numbers are even
    count=0
    for n in nums:
        if n%2==0:
            count+=1
    return count

print(count_even([2, 4, 6, 8, 10, 7]))  # expected 5
print(count_even([]))                   # expected 0

def is_palindrome(text):
    # TODO: return True if text reads the same forwards and backwards
    # ignore case: "Madam" should be True
    rev_text=text.lower()
    rev_text=rev_text[::-1]

    return rev_text[::-1]==rev_text


print(is_palindrome("madam"))   # True
print(is_palindrome("Madam"))   # True
print(is_palindrome("hello"))   # False