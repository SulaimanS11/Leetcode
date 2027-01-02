'''
transpose m

[[1, 2]
 [3, 4]]

[[1, 3]
 [2, 4]]


---


[[1, 2, 3], [4, 5, 6]]

[[1,4],
[2,5],
[3,6]]


loop through row by row, appending each val to a new matrix col by col

len of matrix is the number of columns
len of matrix[0] is the number of rows

create a list of empty lists len rows

then each inner loop we append to index list in the new list of lists created


'''

new_transposed = [[] for n in matrix[0]]

for n in matrix:
    for c, v in enumerate(n):
        new_transposed[c].append(v)


return new_transposed


















