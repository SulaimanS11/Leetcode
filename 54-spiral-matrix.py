# spiral through the matricies in the given order
# right all the way
# down all the way
# left all the way 
# up all the way until before first
# then right all the way
#
#
#
# ok so basically its RIGHT DOWN LEFT UP, REPEAT
#
# so we are given stacked lists which make our matricies
# len of all lists are equal
# we go to end of len
# down to end of number of lists in given matrix
# left all the way to 0 inx
# then up all the way to the list before the first
# repeat with next index onward
#
#
#
#
#
#
#

matrix = [[1,2,3],[4,5,6],[7,8,9]]
visited = set()

rightmost_ind = len(matrix[0]) - 1
bottom_dep = len(matrix) - 1
    
inner_pointer = 0
outter_pointer = 0
current_pos = matrix[outter_pointer][inner_pointer]

visited.add((outter_pointer,inner_pointer))
result = [current_pos]

# go till rightmost_ind or visited
# from ri go to bottom_dep or visited
# go back to 0 on ip or visited
# go back to 0 till one before a visited node on op
# repeat
#
    

# while not all the nodes have been visited



while len(visited) != (len(matrix) * len(matrix[0])):

    while (inner_pointer + 1 <= rightmost_ind) and ((outter_pointer,inner_pointer+1) not in visited):
        inner_pointer +=1
        current_pos = matrix[outter_pointer][inner_pointer]
        visited.add((outter_pointer,inner_pointer))
        result.append(current_pos)

    while (outter_pointer +1 <= bottom_dep) and ((outter_pointer+1,inner_pointer) not in visited):
        outter_pointer +=1
        current_pos = matrix[outter_pointer][inner_pointer]
        visited.add((outter_pointer,inner_pointer))
        result.append(current_pos)

    while (inner_pointer -1 >= 0) and ((outter_pointer,inner_pointer-1) not in visited):
        inner_pointer -=1
        current_pos = matrix[outter_pointer][inner_pointer]
        visited.add((outter_pointer,inner_pointer))
        result.append(current_pos)

    while (outter_pointer - 1 >= 0) and ((outter_pointer-1,inner_pointer) not in visited):
        outter_pointer -= 1
        current_pos = matrix[outter_pointer][inner_pointer]
        visited.add((outter_pointer,inner_pointer))
        result.append(current_pos)


print(visited)
