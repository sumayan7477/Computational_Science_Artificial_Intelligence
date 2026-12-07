def fibonacci_with_memo(n, memo ={}):
    if n in memo:
        return memo[n]
    if n == 0:
        return 0
    if n==1:
        return 1

    memo[n] = fibonacci_with_memo(n-1 , memo) + fibonacci_with_memo(n-2,memo)

    return memo[n]
print(fibonacci_with_memo(1000))


# Time Complexity:
# - Simple recursion: \(O(2^n)\) approximately.
# - Memoization: \(O(n)\), because each Fibonacci number is calculated only once.
# Space Complexity: \(O(n)\), because we store up to n results in the dictionary and use recursive calls.

# For example, fibonacci_with_memo(1000) calculates the result efficiently without repeating unnecessary calculations.