

# if there are a duplicate within k+1 distance return True
# loop over list, if new value
# add to a dict with the value as the index
# each step through the lsit check if we have seen
# if not, add to dict
# if yes, compare with dict index 
# if the same but > than index then change that key to the new duplicates index
#
#

nums = [1,2,3,1]
k = 3
mydict = {}
for c, v in enumerate(nums):
    bob = mydict.get(v)
    if v not in mydict:
        mydict[v] = c
        continue

    if v in mydict and abs(c - bob) <= k:
        print('yay')
        break
    mydict[v] = c
    


print('nooo')






