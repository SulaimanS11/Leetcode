nums = [-1,0,1,2,-1,-4]
nums.sort()


l = 0
m = 0
r = len(nums)-1

# if first positive then break cuz all rest are pos
#
# loop through, i guess until
#

ret = []
for c,v in enumerate(nums):
    
    if v >= 0:
        break
    
    l = c+1
    
    while l < r:
        sums = v +nums[l]+nums[r]
        if sums < 0:
            l += 1
        
        elif sums > 0:
            r -=1

        else:
            ret.append([v,nums[l],nums[r]])
            
            # nether of those work because we need to check individually if l+=1 works still and if r-=1 works still individually
            # l += 1
            # r -= 1






print(ret)
