# () [] {}
# if odd len then false
# ok so store all open thingies in a stack
# second its a closing bracket, pop out top of stack and compare
# if not then break and return false
# if true then continue till next closing is found and repeat
#


s = "()[]{}"

open_b = ['(', '[', '{']
closed_b = [')',']','}']

stack_b = []


for n in s:
    

    if len(s) % 2 == 1:
        print('nooo')
        break
    
    elif n in open_b:
        stack_b.append(n)

    else:
        bob = stack_b.pop()
        if closed_b[open_b.index(bob)] != n:
            print("false", closed_b[open_b.index(bob)], bob)
            break


print("happy")
