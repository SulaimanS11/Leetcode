s = "MCMXCIV"

roman = {'I':1,
         'V':5,
         'X':10,
         'L':50,
         'C':100,
         'D':500,
         'M':1000}
# if I X or C check if 2 of the larger letters come infront of it, or behind it





sum = 0
for n in s:
    
    print(n)

# I can be placed before V (5) and X (10) to make 4 and 9.           IV IX
# X can be placed before L (50) and C (100) to make 40 and 90.       XL XC
# C can be placed before D (500) and M (1000) to make 400 and 900.   CD CM

