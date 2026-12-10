'''reverse polish notation
seems like it works like this

34-5+
so 
3 - 4
-1
-1 + 5


so push 3 then 4 onto stack
then when operant is read
push last 2 from stack and evaluate
then push result back to stack and continue

need to keep in mind that the last one popped from the stack is on the left side so pop and store both then 
pop 1 goes to operand_right
pop 2 goes to operand_left

edge cases to think about:
- list <= 2
- 
'''

stack = []
length = len(tokens)
if length <= 1: return int(tokens[0])
pointer = 0
operands = ["*", "/","+","-"]

while pointer < length:
    bob = tokens[pointer]
    if bob in operands:
        op_r = stack.pop()
        op_l = stack.pop()
        val = int(eval('op_l bob op_r'))
        stack.append(val)

    else:
        stack.append(tokens[pointer])

    pointer+=1

return val
