# conditional statements
num = int(input("Enter a number:"))
print()

if num > 0 :
    print("The number is larger than 0.")
    

month = int (input("Enter the month as a number"))

match month:
    case 1:
        print("January")
    case 2:
        print("February")
    case 3:
        print("March")
    case 4:
        print("April")
    case 5:
        print("May")
    case 6:
        print("June")
    case 7:
        print("July")
    case 8:
        print("August")
    case 9:
        print("September")
    case 10:
        print("October")
    case 11:
        print("November")
    case 12:
        print("December")
    case _:
        print("Invalid month")
   
#    %% positive or negative number
num = int (input("Enter a number:"))

if num==0:
    print("This is zero, which is an even number")
else :
    sign = "positive" if num>0 else "negative"
    kind = "even" if num%2 == 0 else "odd"
    print(f"This number is {sign} {kind} number")
    
    
# slpore test

x1 = float(input("Input x1:"))
x2 = float(input("Input x2:"))
y1 = float(input("Input y1:"))
y2 = float(input("Input y2:"))

if  x1 == x2 :
    type = "vertical line"
else:
    m = (y2 - y1)/(x2 - x1)
    match m:
        case _ if m>0:
            type = "positive slope"
        case _ if m<0:
            type = "negative slope"
        case _ if m==0:
            type = "horizontal line"

print(f"The slope is a \"{type}\"")


# even or odd number
num = int(input("Enter a number"))

is_odd = num % 2
is_even = 1-is_odd
status = ("even" * is_even ) + ("odd" * is_odd)
 
print(f"The number {num} is {status}")


# diffrent temp
loca = input("Enter the continent:")
temp =float(input("Enter the temperature in local unit:"))
if loca == "America":
    temp = 5/9 * (temp-32)
print(f"The temprature in {loca} is {temp:.2f} Cessius.")