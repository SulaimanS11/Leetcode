
def coinChange(self, coins: list[int], amount: int) -> int:

# stupid
# so solving for each sub problem, one solution would have the subproblems be each index leading to the target value ie 'amount'

# so find min coins for every index until amount amount then return the min coins
# else -1

# init amount + 1 indicies cuz 0 indexed


    bob = [float('inf')] * amount+1
    bob[0] = 0                                        # make 0 index 0 cuz 0

    for ind in range(1, len(bob)):  # going from 1 - 11
        
        for c in coins:
            # figure out minimum coins for each index
            if ind >= 0: #skip coins bigger than the index ie val we are finding
                # find minimum, so check min of current vs min of preceeding index findings and add 1 apparently
