# index of first letter in substring or -1
# loop through, if first letters match update return var
# when not match update return var to -1
# if match and reach end of haystack, break and return return var
#
#



haystack = "sadbutsad", needle = "sad"
index_curr = 0
bob = -1
needle_ind = 0



if needle == haystack:
    return 0

if index_curr == len(haystack):
    print('sdaisjdoisajd')
    return -1

if needle == "":
    return 0

while True:

    if index_curr >= len(haystack):
        print('b')
        return -1
    if needle_ind >= len(needle):
        print('a')
        return -1
    
    
    if haystack[index_curr] == needle[needle_ind]:
        if bob == -1:
            bob = index_curr
            index_curr += 1
            needle_ind += 1

            if needle_ind == len(needle):
                return bob
        else:
            if needle_ind == (len(needle)-1):
                return bob

            index_curr += 1
            needle_ind += 1

    else:
        if bob != -1:
            index_curr = bob + 1
            bob = -1
            needle_ind = 0
        else:
            index_curr += 1
            needle_ind = 0
            

