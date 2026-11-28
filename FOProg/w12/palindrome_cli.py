# Palindrome on command line
import sys


def make_palindrome(s):
    return s + s[::-1]


if __name__ == "__main__":
    user_input = sys.argv[1]
    print(make_palindrome(user_input))
