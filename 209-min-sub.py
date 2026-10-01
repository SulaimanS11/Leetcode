nums = [12,28,83,4,25,26,25,2,25,25,25,12]
target = 213

# im a person, i didnt even read the questions correctly
# ok so i cant sort it, it needs to be a SUB ARRAY
# so two pointers, 
# move the pointer that is smallest in until its smaller than or equal to the target
#
l=0
r=len(nums)-1

if sum(nums) < target:
    return 0

while True:
    if sum(nums[l:r+1]) >= target:
        if nums[l] < nums[r]:
            l+=1
            if sum(nums[l:r+1]) > target:
                return r - (l-1)
        else:
            r-=1
            if sum(nums[l:r+1]) > target:
                return (r+1) - l
return 0    





