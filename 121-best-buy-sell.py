prices = [7,1,5,3,6,4]



l = 0
r = 0

max_prices = 0

while r < len(prices):
    if (prices[r] - prices[l]) > max_prices:
        max_prices = prices[r] - prices[l]

    if prices[r] < prices[l]:
        l = r


    r += 1


print(max_prices)
