'''
i want to do this more simply
just append to stack until closing brace, then pop off from stack match and continue

'''

stack = []

for n in s:
    if n in '{([':
        stack.append(n)
    else:
        comp = stack.pop()
        if comp == n:
            continue
        return False


return True
