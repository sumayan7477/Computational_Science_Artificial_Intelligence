# Define a function that prints a greeting to the screen with the user's name.
#  It doesn't return anything.
def print_greeting(name):
    print(f"Hello {name}")

# Define a function that returns a greeting with the user's name. It doesn't print anything.
def return_greeting(name):
    return(f"Hello {name}")

# Test your program
print_greeting("John")
print(return_greeting("John"))


# add
def add(a, b):
    return(float(a)+float(b))

    
# even or odd
def is_even(num):
    # YOUR CODE HERE...
    if num%2==0 : 
        return True
    else : 
        return False
        


def get_sentence(num):
    
    if is_even(num):
        return str(num) + " is even"
    else:
        return str(num) + " is odd"


# leap year
def is_leap(year):
    # YOUR CODE HERE
    return (year % 400 ==0) or ( year % 4 == 0 and year % 100 != 0 )



def get_sentence(year):
    if is_leap(year):
        return f"{year} is a leap year"
    else:
        return f"{year} is not a leap year"


# bug solve 

# Calculate engagement based on likes, comments and shares, which are int
def calc_engagement_score(likes, comments, shares):
    return(likes + (comments * 2) + (shares * 3))


# Classify the video's popularity level based on score
def popularity_level(score):
    if score > 100:
        return "viral"
    elif score > 50:
        return "trending"
    else:
        return "low"

video_likes = 20
video_comments = 15
video_shares = 10

score = calc_engagement_score(video_likes , video_comments, video_shares)
level = popularity_level(score)

print("Score:", score)
print("Status:",level)

# gread calculater

def calc_exam_grade(score):

    if   score >= 18 :
        return 5
    elif score >= 16 :
        return 4
    elif score >= 14 :
        return 3
    elif score >= 12 :
        return 2
    elif score >= 10 :
        return 1
    else :
        return 0
   
def calc_avg(exercises , project , exam_score)   :
    exam_grade = calc_exam_grade(exam_score)

    if exam_grade>=1 and exercises>=1 and project >=1:
        return ((exercises * 0.25)+(project * 0.25) +(exam_grade * 0.5))
    else :
        return 0

def print_report(name , grade):
    print("Student:" , name)
    print("score:" , round(grade,2))