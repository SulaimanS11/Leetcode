
def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
        # if above and in a direction not the same then go diagonal in that direction
        # if on same x then move in y diff
        # if on same y then go in x diff

        # add 1 to timer count for each step
        time = 0


        for i in range(len(points)):
            x = points[i][0]
            y = points[i][1]

            x2 = points[i+1][0]
            y2 = points[i+1][1]


            if x > x2 and y != y2:
                x += 1 if x < x2 else -= 1
                y += 1 if y < y2 else -= 1
                time += 1
            elif x != x2:
                x += 1 if x < x2 else -= 1
                time += 1
            elif y != y2:
                y += 1 if y < y2 else -= 1
                time += 1
            else:
                x_next = next_one_somehow
                x = x2
                x2 = x_next
