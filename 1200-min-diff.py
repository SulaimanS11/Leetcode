# two pointers
# idk homie, seems really easy, just thinking about how to make it more efficient.
# i can sort it then go bottom up, since the other way im thinkning is going to be on^2 so thats not too good
# sort then check bottom and then work upwards
#
#
#







arr = [3,8,-10,23,19,-4,-14,27]


arr.sort()
bob = len(arr)
l = 0
r = 1

min_list = []
min_num = 9999
    
while l < bob and r < bob:
    
    # if lower than min num
    # if same then append
    # else move forward
    marcus = abs(arr[r] - arr[l]) 
    if  marcus < min_num:
        min_num = marcus
        min_list = [[l,r]]

    if marcus == min_num:
        min_list.append([l,r])
    
    if marcus > min_num:
        l = r

    r += 1

print(min_list)


