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


'''
