x = 121

bob = str(x)
bob_first = 0
bob_last = len(bob) - 1

while True:

    print(bob[bob_first] if len(bob) > 1 else None)
    print(bob[bob_last] if len(bob) > 1 else None) 


    if len(bob) <= 1:
        print('hee hee')
        print(bob)
        break
    
    elif bob[bob_first] == bob[bob_last]:
        bob = bob[bob_first + 1:bob_last]
        print(bob)
        print(len(bob))
    else:
        print('peepee')
        print(bob) 
        break


