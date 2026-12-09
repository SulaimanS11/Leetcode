'''
i want to do this more simply
just append to stack until closing brace, then pop off from stack match and continue

'''
# new plan is to match the number of the open with a closed so i dont have to do multiple iff statements
def isValid(self, s: str) -> bool:
    stack = []

    for n in s:
        if n in '{([':
            stack.append(n)
        else:
            if stack and '{(['.index(stack.pop()) == '})]'.index(n):
                continue
            return False


    return True if not stack else False
