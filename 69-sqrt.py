# inital thoughts are
# loop through each number
# add each number to itsself itsself amount of times
# the ansewr is the number before the number that goes over the target
# for 5 would be 2 since 3 goes over, for 10 would be 3 since 4 goes over 


x = 1 # our target number

overflow = 0
answer_num = 0


while overflow < x: # loops through until overflow is equal or greater than x
    
    overflow = 0
    
    for n in range(answer_num):
        overflow += answer_num
   
    if overflow == x:
        break
    if overflow > x:
        answer_num -= 1
        break

    answer_num += 1

print(answer_num)
