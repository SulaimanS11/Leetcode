# two pointers
# idk homie, seems really easy, just thinking about how to make it more efficient.
# i can sort it then go bottom up, since the other way im thinkning is going to be on^2 so thats not too good
# sort then check bottom and then work upwards
#
#
#







arr = [40,11,26,27,-20]
#     [-14,-10,-4,3,8,19,23,27]
#     [-4,0,4]
arr.sort()
bob = len(arr)
l = 0
r = 1

min_list = []
min_num = abs(arr[1]-arr[0])
    
while l < bob and r < bob:
    print(arr[l],arr[r])
    # if lower than min num
    # if same then append
    # else move forward
    marcus = abs(arr[r] - arr[l]) 
    if marcus < min_num:
        min_num = marcus
        min_list = [[arr[l],arr[r]]]

    elif marcus == min_num:
        min_list.append([arr[l],arr[r]])
    
    l+=1
    r += 1

print(min_list)


