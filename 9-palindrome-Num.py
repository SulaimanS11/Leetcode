x = 121

    def isPalindrome(self, x: int) -> bool:
        bob = str(x)
        bob_first = 0

        while True:
            bob_last = len(bob) - 1
            
            if len(bob) <= 1:
                return True

            elif bob[bob_first] == bob[bob_last]:
                bob = bob[bob_first + 1:bob_last]

            else:
                return False



