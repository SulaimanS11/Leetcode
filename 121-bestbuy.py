# two pointers
# left pointer must be the smallest amount 
#


prices = [1,7,6,4,3,1]

l = 0
r = 1
max_ret = 0

while r != len(prices):
    
    if prices[l] < prices[r]:
        max_ret = max(max_ret, (prices[r] - prices[l]))
        
        
    else:
        l = r
        


    r += 1
print(max_ret)
