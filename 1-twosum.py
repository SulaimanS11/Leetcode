# doing the better solution that is subtracting the current number with the target
# then finding the remaining number in the list
#



nums = [2,7,11,15], target = 9

for c,v in enumerate(nums):
    to_find = target - v

    if to_find in nums[c+1:]:
        found_ind = nums[c+1:].index(to_find) + (c+1)

        print(nums[c+1:].index(to_find))
