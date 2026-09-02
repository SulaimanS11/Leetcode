nums = [1,2,3,1]


# loop through the list each time with each variable in the list to check if there is a matching variable
#

for n in nums:
    for j in nums:
        if n == j:
            return True

return False
