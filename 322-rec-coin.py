'''
lets do this recursively

find a base case to solve

follow the 3 rules of recursion:
    - base case must be correct
    - recursie calls shrink to a base case
    - assume recursive calls are correct

break the problem down to think of a base case

problem wants to find the minimum coins for a target number
2 = 1 + 1

it is a counting problem, ie a sum of numbers
a sum of smaller amounts to add up to a larger amount

so base coins would be 0 and 1 as usual

so target 2 with coins [1, 2] could be the function of (target - current_coin)
+ current_ooin


in the 2 case it would be minimum coins of 0 which would return 0 plus the coin amount 2 then that woud return 2 wich ---

ok not really first iteration would be min coins of 1 + coin which would give 2, and we know the minimum is 1 coin so if we move on
the next iteration would be min coins of 0 which is 0 then + 2 which gives 2 which is incorrect so i think we need to chane it to + 1 since that is the actual coin # of elements
so it can be the (target - coin) + 1 (ie the number of coins)

we build up from the bottom up to find the minimum rising so that the vales can be reused for larger amounts



now we just need to skip if the values of the coin - target go below 0 and somehow if it does not equal the target it return 0



so we are:
return 1 if 1
return 0 if -

target = min_coins(target-coin) + 1 and this should propogate lower until a minimum and build upwards

the non working values are still a question to me



'''


def min_coins(coins: list[int], target: int) -> int:
    coins.sort()
    if target == 0:
        return 0
    
    lowest = float('inf')

    for coin in coins:
        if target - coin >=0:

            lowest = min(lowest, min_coins(coins, target-coin) + 1)
            


    return lowest if lowest <= target else float('inf')

print(min_coins([5,2], 11))

