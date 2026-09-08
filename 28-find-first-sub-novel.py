# index of first letter in substring or -1
# loop through, if first letters match update return var
# when not match update return var to -1
# if match and reach end of haystack, break and return return var
#
#



haystack = "sadbutsad", needle = "sad"
index_curr = 0

while True:
    
    if haystack[index_curr] == needle[0] and (bob >= 0):
        bob = index_curr

    elif needle_ind == (len(needle) - 1):
        return bob
    
    elif (bob >= 0) and haystack[index_curr + 1] == needle[needle_ind + 1]:
        index_curr += 1
        needle_ind += 1

    elif index_curr == len(haystack):
        return -1

    else:
        bob = -1
        index_curr += 1
        needle_ind = 0


