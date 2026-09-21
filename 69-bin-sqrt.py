x = 1

l = 0
r = x

# while true
# m 

ret = 0

while l < r:
    m = (r - l) // 2

    if ( m*m ) > x:
        r = m + 1

    elif (m*m) < x:
        l = m+1

    else:
        ret = m
        break


print(ret)
