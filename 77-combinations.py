n = 4, k = 2
ret_list = []

def backtrack_combination(ind, path:list):
    if ind == length:
        ret_list.append(path[:])
        return
    
    for number in range(1,n):
        path.append(number)
        backtrack_combination()
        path.pop()

"""
    so the thought is
    well, have a temp list
    we append the current number
    then we start the backtracking
    so this will start at the current number and keep adding numbers until we hit the lenth
    then once path is list len
    return and add that to the final list
    then we continue on, we append the number
    it will cycle through all of 1 from -1 down
    then we will pop until temp list is empty then do the same for all remaining possible numbers in the range of 1 to n


    """
