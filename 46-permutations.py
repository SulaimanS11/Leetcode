# max amount of permutations of a list
#

nums = [1,2,3]

return_list = []

temp = []
for c,v in enumerate(nums):
    temp = []
    temp.append(v)
    for l,w in enumerate(nums):
        if l == c:
            continue
        temp.append(w)


