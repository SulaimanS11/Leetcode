


# ok so my idea is that since it is always the missing number in the range of the lenth of the arg array
# i was thinking i could convert it to a dict using enumerate
# with the key being the index and the val being the val
# then loop through and if the key does not match the val then its cooked.
#
# I would need a sorted array for this
# i could lowkey just sort then compare c v from enumerate
# ong homie

nums = [0,1]


nums.sort()

for c, v in enumerate(nums):
    if c != v:
        print(c)

print(len(nums))



# need to remember that .sort() sorts the list IN PLACE then returns None
# if I want to sort a list then assign that new sorted list to a variable i need to use the method sorted(nums)
# that way I dont run into a typeerror iterating through the new variable
#
#
#
#
# The best way is to take the sum of nums then the sum of the range of the len of nums (plus 1) then subtract
# this gives the difference which is the missing number obviously
#
#
# and obviously you add +1 to the len cuz range goes from 0 to n NOT INCLUDING n
# therefore we add the 1
