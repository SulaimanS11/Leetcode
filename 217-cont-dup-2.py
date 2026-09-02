# solution 2
# first solution worked but was too slow, idea is to use python build in functions to potentially speed up my alg
#

nums = [1,2,3,1]


for c,v in enumerate(nums):
    if v in nums[c+1:]:
       return True

return False



# just found out the better way
# convert the list into a set then compare the length with the original array.
# that is literally so smart 
#

num_set = set(nums)

if len(num_set) == len(nums):
    return False
return True
