# so my thought was that instead of backtracking i just do this instead lol
#
#
# this somehow worked and was actually faster than everybody idk how lol alhamdulillah
#
# this beats 100% of solutions in time and 85% in complexity
#
# pretty brute force though
# 
# they kind of lied in the description by saying that s will contain eng letters and digits
# one of their tests was for only numbers so thats what the first check is for


class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        if s.isdigit():
            return [s]

        temp = [] # list of permutations to return
        perm = "" # literally just a list to keep track of the letters that have occured so far because this breaks if a number is the first letter without
        for n in s: # loop through string
            if n.isalpha(): # if its a letter
                
                if not temp: # if return list is empty append permutations
                    temp.append(n.upper()) 
                    temp.append(n.lower())
                    perm = perm + n # again just adding to string so we know if a letter has already occured in the list to make the else portion work without breaking

                else:
                    if perm: # without this check we add a duplicate that we do not need to
                        temp.extend(reversed(temp)) # reverse the extended list so that the adding upper and lower to everything in the return list works and lower does not get paired with lower again
                    perm = perm + n # same thing idk if i need this lol but ill check

                    for c,v in enumerate(temp): # need enumerate just to change the string in place
                        if c % 2 == 0:
                            temp[c] += n.upper()
                        else:
                            temp[c] += n.lower()
            else:
                if not temp: # empty list not a letter
                    temp.append(n)
                    temp.append(n)
                else:
                    for c, v in enumerate(temp): # same thing just without having to flip between cuz its not a letter
                        temp[c] += n
                        
        return temp
