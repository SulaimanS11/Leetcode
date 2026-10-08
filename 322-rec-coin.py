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

'''
ok so my new method can use return 0 as its base case
this way it always needs to bubble down to 0 since it needs to equal the target
if it does not we can exit the loop and return a failure flag



the thought is that we go through each number and find the minimum amount of coins it takes for that and lower to be met

so for 5 with coins 2 and 1
we go to 3 then 1 then -1 and return failure all the way up,


so if it was 5 with 1 2
then we could find 4 which would find 3 2 1 which would find 0 then return 1 + 1 + 1 + 1 + 1

we are looping now so we need to keep track of the solution with the least amount of coins per function call

create a temp var to keep track of the least per function

will bubble upward


so for 5 then 1 would be 0+1 1+1 2+1 3+1 4+1 then we loop to 2 then then it would be 

-so we need a temp variable to store the minimums
-maybe sort the list of coins
-we need a base case of 0
-and we need an end case that returns the min coins or inf if we cannot sum to it that we can convert later

'''

def min_coins(coins: list[int], target: int) -> int:
    if target == 0: return 0

    temp_best = float('inf')


    for coin in coins:
        if target - coin >= 0:
            temp_best = min(temp_best, min_coins(coins, target-coin)+1)

    return temp_best 


target = 2
coins = [1,2]
bob = min_coins(coins, target)
print(bob)
