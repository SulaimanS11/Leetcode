nums = [-4,-1,0,3,10]
Output = [0,1,9,16,100]




bob = [n * n for n in nums]
bob.sort()

print(bob == Output)

