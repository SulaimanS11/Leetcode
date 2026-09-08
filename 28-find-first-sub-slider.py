haystack = "abc"
needle = 'c'

p1=0
p2=0

if needle == "":
    return 0
if len(needle) > len(haystack):
    return -1
while True:
    if p1 >= len(haystack) or p2 >= len(needle): break   # make sure to stop before indexerrors

    if haystack[p1] == needle[p2]: # loop if matching
        p1_temp = p1

        while True:

            p1_temp+=1
            p2+=1
            
            if p1_temp >= len(haystack) or p2 >= len(needle): break
            
            if haystack[p1_temp] != needle[p2]:
                p2 = 0
                break

    if p2 >= len(needle): 
        break
        

    p1 += 1
