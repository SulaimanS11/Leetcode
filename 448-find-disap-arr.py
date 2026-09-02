






# 
# 1 to n, find all numbers that are not in that liste
# n is the len on nums
# so 1 to len(nums)
#
# same answer as before basically, loop through with enumerate
# add 1 to c
# compare with v
# if off then append to return list
# sort first
#
#


nums = [4,3,2,7,8,2,3,1]


nums.sort()                   # sorts in place then returns None

nums = set(nums)
print(nums)
inc = 1
return_list = []
for c, v in enumerate(nums):
    # problem if the list is 134567 everything after 1 will be added 
    # when a mismatch is found, i could increase c by one more
    # ok so sort it, turn it into a set
    # have c be incremented by a var that starts at 1 then increases each time a missing num is found
    print(c, v)
    if (c + 1) != v:
        
        return_list.append(c + inc)
        inc += 1

print(return_list)
    
