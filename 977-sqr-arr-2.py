def sortedSquares(self, nums: list[int]) -> list[int]:
        # find ind of >= 0
        # make neg val list, flip all vals to pos
        # insert into sorted positive list in ologn time bin search and insert

        if nums[0] >= 0:
            return [n*n for n in nums]

        # step 1
        ind_pos = None
        for c,v in enumerate(nums):
            if v >= 0:
                ind_pos = c
                break
        
        if ind_pos == None:
            bob = [n*n for n in nums]
            bob.reverse()
            return bob

        # step 2
        to_insert = [abs(n) for n in nums[:ind_pos]]
        to_insert.reverse()
        # step 3
        def bsort(ins, list_pos):   
            l = 0
            h = len(list_pos)


            while l < h:
                
                mid = (l+h) // 2

                if ins > list_pos[mid]:
                    l = mid + 1
                
                else:
                    h = mid

            return l

        
        # step 4
        list_ret = nums[ind_pos:]
        merged_list = []
        
        i,j = 0,0

        while i < len(to_insert) and j < len(list_ret):
            if to_insert[i] < list_ret[j]:
                merged_list.append(to_insert[i])
                i+=1
            else:
                merged_list.append(list_ret[j])
                    j+=1

        merged_list.extend(to_insert[i:])
        merged_list.extend(list_ret[j:])



        return [n*n for n in list_ret]







print(nums == Output)
