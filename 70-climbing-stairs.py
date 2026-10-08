'''
    climbing stairs problem

    n number of ways to climb up a number of stairs

    can only take 1 step or 2 steps

    how many combinations can we make out of 1 and 2

    so for a 2 height stair we have 1 1 and 2

    i mean lowkey this is exactly the same as the smallest coins problem its just that the coins are always going to be 1 and 2
    and that we dont look for the lowest we just + 1 if we reach a base case through a specific tree
    so any tree that reaches the bottom means that a unique branch reached the bottom, then we add one to that, so only use 0 as a base case then,

    so if we reach 0, plus 1
    and branch off from using steps -1 and -2


    '''
n = 6
@cache
def stairs_com(n:int) -> int:
    if n == 0:
        return 1 # means we reached the base case, so a valid branch
    elif n == 1:
        return 1
    elif n == 2:
        return 2
    
    return stairs_com(n-1)+stairs_com(n-2)

print(stairs_com(n))
