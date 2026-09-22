x = 16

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

# x = 16 is giving 3 for God knows why. ret = 0, m = 8, r = 7, m = 3 < x, ret = 3 l = 4, m = 4 + (7-4) // 2 = 4 + 1 = 5
# m = 5 l = 4 r = 7
# r = 5-1=4
# l = r so breaks on when its supposed to work rip
# while l <= r then that works

ret = 0

while l <= r:
    m = l + (r - l) // 2

    if ( m*m ) > x:
        r = m - 1

    elif (m*m) < x:
        ret = m
        l = m+1

    else:
        ret = m
        break


print(ret)
