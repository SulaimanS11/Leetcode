'''
i thought this was super cool so i thought i would try this myself.

recurse from the bottom up

start with empty list

if digit start a branch with just the digit and then add 1 to i

have a base case where if i == the length of s return the word

if alpha branch off with upper and lower
basically it, really clean

'''

def letterCasePermutation(self, s: str) -> list[str]:
    
    ret_list = []


    # fixing the defaults and the type hinting took it from 49ms to 3ms
    def perm(word_app:str, i:int) -> None:
        if i == len(s):
            ret_list.append(word_app)
            return

        if s[i].isalpha():
            perm(word_app + s[i].upper(), i+1)
            perm(word_app + s[i].lower(), i+1)
        else:
            perm(word_app + s[i], i+1)

    perm()
    return ret_list
