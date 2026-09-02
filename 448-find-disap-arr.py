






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

len_org = len(nums) + 1           #gives the range to aim for
nums.sort()                   # sorts in place then returns None

nums = set(nums)
print(nums)


range_nums = list(range(1,len_org))
return_list = []


# copare set list to range_nums
# whatever is missing add to list and return

for n in range_nums:
    if n not in nums:
        return_list.append(n)


print(return_list)
