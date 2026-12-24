secret_message = "l[A0IM'eneXtP bm7eF qo|n. ~tShTeE db rJiwd=g,e0 Ga t* !1Z9]:70i0^.9&}"
#hint_1=secret_message[5:]
#hint_2=hint_1[:-3]
decoded_message = secret_message[5:-3:2]
print(decoded_message)


# reverce test 
sentence = "I am a CSAI Student"
reversed_sentence = sentence[::-1]
print(reversed_sentence)

# text in middle of another text
s1 = input("Enter the first string:")
s2 = input("Enter the Second string:")

# Short hand for faster result
mid = int(len(s1)//2)
print(f"{s1[:mid]}{s2}{s1[mid:]}")

# celcious to farrenheit
Fahrenhei = float(input("Enter temprature in Fahrenhei"))
celsius =round( (5/9)*(Fahrenhei-32),2)


#  workout monitor  
# debugging and testing the code
activity_id = "DAY-WORKOUT-28"
session_mins = 30
sessions = input(f"How many {session_mins}-min session did you take this week?\n")
weekly_goal_hours = input(f"what is your goal (in hours)?\n")

activity_name = activity_id[4:][:-3]

total_minutes = session_mins*float(sessions)
weekly_goal_minutes = float(weekly_goal_hours)*60
percentage = (total_minutes/weekly_goal_minutes)*100

print("Activity:",activity_name, sep=".")
print(f"Sessions taken : {sessions}")
print(f"total time: {total_minutes}.mins")
print(f"progress : {total_minutes}/{weekly_goal_minutes} mins ({percentage:.2f}%)")