
def subsets(nums: list[int]) -> list[list[int]]:
    """
    # need to return 2^n of the length of the array
    # no duplicates
    # no empty inputs
    # all unique numbers


    # recursion should work well
    
    3 rules:
    - base case correct
    - must get smaller
    - assume they are correct


    need a list to hold the subsets

    [] [1] [2] [3] [4] [1,2] [1,3] [1,4] [2,3] [2,4] [3,4] [1,2,3] [2,3,4] [1,2,4] [1,3,4] [1,2,3,4]


    len = 4
    1 4 6 4 1      = 2^4

    len = 3
    1 3 3 1        = 2^3

    n! / (n-k)! - 1!

    """


    ret_list = [[]]
    
    for n in nums:
        add_list = []
        for b in ret_list:
            add_list.append(b+[n])
        ret_list.extend(add_list)
    return ret_list



nums = [1,2,3]
bob = subsets(nums)

print(bob)
