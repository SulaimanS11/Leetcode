# trying out the popping method
#
# so while loop
# pop first row
# pop last of all columns
# pop reverse of last row
# pop first of all remaining rows
#
#[
# [0,0,0,0],
# [0,0,0,0],
# [0,0,0,0]
#]

bob = []


while matrix:
    # step 1
    bob += matrix.pop(0)
    # step 2

    if matrix and matrix[0]:
        for n in matrix:
            bob.append(n.pop())
    # step 3
    if matrix:
        bob += matrix.pop()[::-1]
    # step 4
    if matrix and matrix[0]:
        for n in matrix[::-1]:
            bob.append(n.pop(0))
