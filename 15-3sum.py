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
    if v > 0:
        break
    
    if c>0 and nums[c] == nums[c-1]:
        continue



    l = c+1
    r = len(nums)-1
    while l < r:
        sums = v +nums[l]+nums[r]
        if sums < 0:
            l += 1
        
        elif sums > 0:
            r -=1

        else:
            ret.append([v,nums[l],nums[r]])
            
            while l < r and (nums[l] == nums[l+1]):
                l += 1
            
            while l < r and (nums[r] == nums[r-1]):
                r-=1
            l+=1
            r-=1




print(ret)



# i found this and i want to look at it later
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        cnt = Counter(nums)

        ans = []
        if cnt[0] >= 3:
            ans.append([0, 0, 0])

        uniq = list(set(nums))
        uniq.sort()
        rb = len(uniq) - 1
        for l in uniq:
            if l >= 0:
                break
            rb = bisect.bisect_right(uniq, -l * 2)-1
            for ri in range(rb, -1, -1):
                r = uniq[ri]
                m = -(l + r)
                if m > r:
                    break
                if m in cnt:
                    dbl = m==l or m==r
                    if dbl and cnt[m]>=2 or not dbl:
                        ans.append([l, m, r])
        return ans
