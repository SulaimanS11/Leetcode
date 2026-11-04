# max amount of permutations of a list
#

nums = [1,2,3]
output = [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]


return_list = []

temp = []

''' loop through each index with all other indexes
# 1 2 3 | 1 3 2 | 
#
# reverse list after each loop?

base cases?
- len == 1 return
- len == 0 return []

'''

def backtrack(start,end):
    if start == end:
        return_list.append(nums[:])
        return

    for i in range(start, end): # 0 1 -- 0 0 = 0 0 -- back -- ret 01 -- 0 1 = 1 0
        nums[start], nums[i] = nums[i], nums[start] # learnt that this double assignment saves space by not needing temps and swapping vals
        backtrack(start+1,end)
        nums[start], nums[i] = nums[i], nums[start]
result=[]
backtrack(0,len(nums))

