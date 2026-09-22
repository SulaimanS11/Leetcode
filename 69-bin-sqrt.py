x = 5

l = 0
r = x

# 0 1 2 3 4 5
# m = 2
# ret = 0
# l = 3
# 
# 3 4 5
# m should equal 4
# m = 5 - 3 // 2 = 1 something in my math is wrong so currently im getting the middle amount between not middle number
# oh lol i derrived it myself now i guess, to get the middle number r-l)//2 then add to l
#
# ok now m will be 4
# m^2 is > x
# another error found r should decrement by 1 or become 1 less than m which makes more sense
#

ret = 0

while l < r:
    m = l + (r - l) // 2

    if ( m*m ) > x:
        r = r - 1

    elif (m*m) < x:
        ret = l
        l = m+1

    else:
        ret = m
        break


print(ret)
