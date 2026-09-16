nums = [-4,-1,0,3,10]
Output = [0,1,9,16,100]

# find first index that is 0 or higher
# flip sign of all numbers before that
# insert into new list using ologn sort
#
#

# pos of first n >= 0
num_of_pos = None
for c,v in nums:
    if v >= 0:
        num_of_pos = c
        break

# list of negatives flipped to positive
neg = []
for n in nums[:c]:
    neg.append(abs(n))



# create sort alg to go through as insert the neg list into the sorted remaining positive numbers
#
ret = [nums[c:]]
[0,3,10]
4, 1
def bsort(b, listy):
    
    low = 0
    high = len(listy)
    
    while low < high:

        mid = (low + high) // 2

        if listy[mid] < b:
            low = mid + 1
        else:
            high = mid
    return low







print(nums == Output)
