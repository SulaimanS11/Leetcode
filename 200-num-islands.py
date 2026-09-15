# loop through list
# if 1 then add 1 to num_islands
# make all connecting to that 1 including itself a 0
from collections import deque




def numIslands(self, grid -> int):
    m = len(grid)
    n = len(grid[0])


    num_islands = 0
    # idk man something like add left right down to deque
    # 
    def bfs(i, j):

        current_pos = grid[i][j]
        bob = deque()

        # not a while loop like i though it is a recursive alg obviously


        if i < 0 or j < 0 or i >= m or j >= n or grid[i][q] != '1':
            return

        else:
            current_pos = 'o'

            bfs(i,j+1)
            bfs(i,j-1)
            bfs(i+1,j)
            bfs(i-1,j)


        




    for i in range(m):
        
        for q in range(n):
            
            if grid[i][q] == '1':
                num_islands += 1
                bfs(i,q)

