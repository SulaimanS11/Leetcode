# so math and stuff abs of diff of x x2 y y2 is time
#

time = 0

for i in range(len(points)-1):
    x = points[i][0]
    y = points[i][1]
    x2 = points[i+1][0]
    y2 = points[i+1][1]

    time += max(abs(x-x2), abs(y-y2))
return time
