# allows for memoization
@cache
def fib(self, n: int) -> int:
    if n == 1:
        return 1
    elif n == 0:
        return 0

    return fib(n-1) + fib(n-2)

# this one is very easy, it giin the description
