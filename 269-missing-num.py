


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

