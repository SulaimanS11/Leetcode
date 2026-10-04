
def coinChange(self, coins: list[int], amount: int) -> int:

    # so solving for each sub problem, one solution would have the subproblems be each index leading to the target value ie 'amount'

    # so find min coins for every index until amount amount then return the min coins
    # else -1

    # init amount + 1 indicies cuz 0 indexed
    bob = [amount+1] * (amount+1)
    bob[0] = 0                                        # make 0 index 0 cuz 0
    
    for ind in range(1, len(bob)):  # going from 1 - 11
        
        for c in coins:
            # figure out minimum coins for each index
            if ind - c >= 0: #skip coins bigger than the index ie val we are finding
                # find minimum, so check min of current vs min of preceeding index findings and add 1 apparently

                # dont understand this at all what so ever
                # starting to understand it,
                # so the number will go back to earliest possible coin or number it can full from then add one since lets say ind = 5 then it goes to 0 then since 0 + 5 = 5 then you add 1 to the 0 value which is 0 + 1 which then gives 5 and so on, so if it was 10, 0 ind would be 0, 5 ind would be 1 and 10 would look back to 5 which would return 1 and then plus 1 to that giving it 2 which is the correct answer
                bob[ind] = min(bob[ind], bob[ind - c] + 1)

    print(bob[amount])

    return bob[amount] if bob[amount] != (amount+1) else -1
