# actual fastest solution using dict
#
#

# ok so we create an empty hash, we loop throguh the list and add the c, v from our enumeration to the empty dict as we go.
# we then check for the target - v for the current node in the hash
# then return the index associated with the key, key is the literal var in num and the value of the hash is the corresponding index
#



nums = [3,2,4]
target = 6

dict = {}

for c, v in enumerate(nums):
    to_find = target - v

    if to_find in dict:
        print(c,dict[to_find])

    dict[v] = c

    
