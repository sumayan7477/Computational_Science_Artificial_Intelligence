sentence = input("Enter a string:")

for cher in sentence:
    print(cher)
    

num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))

if num1 > num2 :
        print("The first number cannot be bigger")
else:
    for i in range(num1 , num2+1):
        print(i , end =" ")


num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))

if num1 > num2 :
        print("The first number cannot be bigger")
else:
    for i in range(num1 , num2+1):
        print(i , end =" ")


pin = "5031"

# Assign default values
smallest_digit = 10
largest_digit = -1

# YOUR CODE HERE
for char in pin:
    digit= int(char)
    if digit<smallest_digit:
        smallest_digit=digit
    if digit>largest_digit:
        largest_digit=digit
        


k = 10

# YOUR CODE HERE...
factorial = 1
i=1
while i<= k :
    factorial = factorial*i
    print(factorial)
    i= i+1

k = 10

n = int (input("Enter the value of "))

a = 0
b= 1
for i in range(n):
    print(a, end =" ")
    temp=a
    a=b
    b=temp+b
    

n = int (input("Enter the number of rows for the rhombus: "))

while n%2==0:
    n = int (input("Enter the number of rows for the rhombus: "))

for i in range(1,n+1):
    if i<= (n+1)//2:
        stars = i
    else:
        stars = (n - i) + 1
    spaces =  (n + 1)//2 - stars
    print(" " * spaces + "* "* stars +"  "*spaces + "* "*stars  +"  "*spaces + "* "*stars  )
