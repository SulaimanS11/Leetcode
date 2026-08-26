# () [] {}
# if odd len then false
# ok so store all open thingies in a stack
# second its a closing bracket, pop out top of stack and compare
# if not then break and return false
# if true then continue till next closing is found and repeat
#


s = "()[]{}"

class Solution:
    def isValid(self, s: str) -> bool:
        open_b = ['(', '[', '{']
        closed_b = [')',']','}']

        stack_b = []


        for n in s:
            

            if (len(s) % 2 == 1) or (len(s) == 0):
                return False

            elif n in open_b:
                stack_b.append(n)

            # if closed runs out before open
            # if only open

            elif n in closed_b:
                if not stack_b: return False
                bob = stack_b.pop()
                if closed_b[open_b.index(bob)] != n:
                    return False
            
            else:
                return False

        return True if not stack_b else False
