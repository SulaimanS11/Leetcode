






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



# ok ok so what we are trying to do is look at every value in the list, then use those values as the indexes in the list, so since all the numbers that are needed in the list are in the range of 1 to len nums, we use the range to look through the list at each index we use those values since there should be a sufficient amount of numbers to satisfy 1 to len, we use the values to mark the index, that way we know what numbers we found that are actually there. so if we found an 8 somewhere we flip index 7 since that would correspond to the 8 slot and so on, and any number that repeats goes back to the same number so if its flipped already it stays and ocntinues or just flips it, that way every index in the array is checked and every number that should be in the list is flipped. so whatever is not flipped would be shown by the index number if the value for that index is not flipped. so we just loop through that, whatever is not flipped we append that index plus 1 to the return list and return that at the end
#


