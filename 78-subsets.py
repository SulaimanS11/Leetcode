class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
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


        ret_list = set()


        def rec(x) -> None:
            inter = tuple(x)
            if inter in ret_list:
                return

            ret_list.add(inter)


            rec(x[:-1])
            rec(x[1:])

        rec(nums)
        
        ret_list = list(ret_list)
        ret_list = [list(n) for n in ret_list]
        return ret_list
