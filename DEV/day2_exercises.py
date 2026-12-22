def count_even(nums):
    # TODO: return how many numbers are even
    count=0
    for n in nums:
        if n%2==0:
            count+=1
    return count

print(count_even([2, 4, 6, 8, 10, 7]))  # expected 5
print(count_even([]))                   # expected 0