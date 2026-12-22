def two_sum(nums, target):
    # TODO: return indices of two numbers that add up to target
    seen={}
    for i,n in enumerate(nums):
        x=target-n
        if x in seen:
            return [seen[x],i]
        seen[n]=i

print(two_sum([2, 7, 11, 15], 9))   # expected [0, 1]
print(two_sum([3, 2, 4], 6))        # expected [1, 2]
print(two_sum([3, 3], 6))           # expected [0, 1]