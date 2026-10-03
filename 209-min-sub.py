nums = [12,28,83,4,25,26,25,2,25,25,25,12]
target = 213

# im a person, i didnt even read the questions correctly
# ok so i cant sort it, it needs to be a SUB ARRAY
# so two pointers, 
# move the pointer that is smallest in until its smaller than or equal to the target
#
# This does NOT work




# ok so new plan, two pointers
# a for loop will be the right pointer and left init to 0
# increase size of sub array until its larger than target
# then decrease l until its smaller than t and continue asudhiudhsaiudh

l = 0
total = 0
min_sub = 0

# looping through nums
for c, v in enumerate(nums):
    total += v      # adding v to total each interation until total >= target
    
    # when at >= target
    if total >= target:
        # update min_sub array
        if min_sub == 0:
            min_sub = c - l + 1
        else:
            min_sub = min(min_sub, c - l + 1)
        # try and get less than target again so we can continue finding the smallest sub array till the end of the arr
        while total >= target:
            total -= nums[l]
            l += 1

            if total >= target:
                min_sub = min(min_sub, c - l + 1)


print(min_sub)



