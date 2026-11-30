def reverse_string(s):
    if len(s) <= 1: # base case
        return s
    else: # recursive case
        return reverse_string(s[1:]) + s[0]

string = input("Give a string: ")

print(f"Your string reversed: {reverse_string(string)}")
