# two pointers
# go inward keep count
# 



arr = [2,2,2]

l = 0
r = len(arr)-1


# my idea is to go inward
# if l < l+1 and r > r-1
# go inward one
# if one is not then move that one inward and reset count
# continue until center then update return value and return
#
count = 0

while l <= r:
    if arr[l] < arr[l+1] and arr[r] < arr[r-1]:
        l +=1
        r-=1
        count +=2
    
    elif l == r:
        count +=1
        break

    else:
        break


print(count)
