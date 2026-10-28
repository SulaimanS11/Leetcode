# max amount of permutations of a list
#

nums = [1,2,3]
output = [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]


return_list = []

temp = []

# loop through each index with all other indexes
# 
for c,v in enumerate(nums):
    temp = []
    temp.append(v)
    for l,w in enumerate(nums):
        if l == c:
            continue
        temp.append(w)


