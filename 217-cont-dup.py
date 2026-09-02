nums = [1,2,3,1]


# loop through the list each time with each variable in the list to check if there is a matching variable
#

for c,v in enumerate(nums):
    for j in nums[c+1:]:
        if j == v:
            return True

return False
