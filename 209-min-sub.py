nums = [2,3,1,2,4,3]
target = 7


nums.sort(reverse=True)

total = 0

for c,v in enumerate(nums):
    
    if total >= target:
        print(c+1)
        break
        # return c+1

    total += v


