# find the singular number in the array


nums = [2,2,1]
# soooooooooooo bit manipulation
# we will be using the xor operator to solve this
# running the xor through our list will have us end up with the bits that do not have a duplicate in the array
# this is bevause after each duplicate the bits will be set to 0, so after the whole list is iterated through
# the remaining bits will be the bits that did not have a duplicate
# ie the only number in the list without a duplicate
#
#

bob = 0
for n in nums:
    bob = bob ^ n


print(bob)

