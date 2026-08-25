# Version 1
# get len of list
# loop through n strings
# check 0 to n of each string
# for 0+n index add to prefix
#


# idkman



# Version 2
# add all of 0th string to the word
# then go through each remaining string and keep what matches from the start
#



strs = ["aaa","aa","aaa"]

bob = strs[0]

strs.pop(0)



for n in strs:
    pp = ""
    
    for c,v in enumerate(n):

        if len(bob) == 0:
            break
        elif c > len(bob)-1:
            break
        

        elif n[c] == bob[c]:
            pp = pp + v
        else:
            break

    bob = pp


print(bob)


