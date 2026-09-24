arr = [0,0,0,0,0,0,1,0,0,0,0,0,4,6,8]

l = 0
r = 0
p = 1
count = 0
maxi = 0
bob = len(arr)-1

while p+1 <= bob:
    if arr[p] > arr[p-1] and arr[p] > arr[p+1]:
        l = p-1
        r = p+1
        count=3

        while (l-1)>=0 and arr[l] > arr[l-1]:
            l-=1
            count+=1
            
        while (r+1)<=bob and arr[r]>arr[r+1]:
            r+=1
            count+=1

        if count > maxi:
            maxi=count
    count = 0
    p+=1



print(maxi)

