'''
reverse a linked list from the specified values

so node.val

need to flip list around

ok what i can think of



step 1

    traverse to left_index

    run reverse alg to right_index


step 2

connect node previously before left to right_index and

connect left_index to node previously after right_index


could store both those nodes when those nodes are found during the reversal algoritm, ie when condition is met then store them for later use

we need 3 pointers for the reversal algorithm: prev front curr

then 2 for before_left and after_right


edge cases i can think of:
    
    reverse starts at the start

    reverse ends at end

    no reverse

    reverse of 0 nodes

'''

prev = None
curr = None
front = 

