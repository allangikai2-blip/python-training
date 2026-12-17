#Take three inputs from a user, separately. Print the largest of the numbers.
#Hint: Determine what type of data is taken in as input.
#Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,if the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
# Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
#if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print "Conditions not met"
# Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access   granted", otherwise print "Access denied"
# Write a Python program that checks if a variable student_score is greater than 90. If true, check if the attendance is greater than 80. If both conditions are true, print "Excellent student", otherwise print "Good score, but attendance needs improvement"


x=3
y=7
z=5

if x>y and x>z:
    print('x is greatest')
elif y>x and y>z:
    print('y is greatest')
elif z>x and z>x:
    print('z is greatest')
else:
    print('not applicable')


x=15
y=130
if x>10 and x<20:
    print('is above 10 and below 20')
if y>100:
    print('y is greater than 100')
if x>10 and x<20 and y>100 ==False:
    print('number out of range')
else:
    print('conditions met')

#1.Assume start_date = '2024-01-01' and end_date = '2024-12-31'. Write a conditional statement that checks:
#If start_date comes before end_date, print "Valid period",
#If start_date is after end_date, print "Invalid period".
#@If both dates are the same, print "One-day period".
#2.Given two strings str1 and str2, write a conditional statement that checks:
#If str1 is longer than str2, print "str1 is longer".
#If str2 is longer than str1, print "str2 is longer".
#If both have equal length, print "Both are of equal length".

start_date =2024,12,31
end_date=2024,12,31
if start_date < end_date:
    print('valid period')
elif start_date>end_date:
    print('invalid period')
if start_date==end_date:
    print('one day period')

stg_1=23
stg_2=23
if stg_1>stg_2:
    print('stg_1 is longer')
elif stg_2>stg_1:
    print('stg_2 is longer')
if stg_1==stg_2:
    print('they are equal')

#3.Given a list valid_ids = [101, 102, 103] and a variable user_id = 105, write a conditional statement that:
#Prints "Access Granted" if user_id is in valid_ids.
#Prints "Access Denied" if user_id is not in valid_ids.
#4.Given a variable value that could be of any type, write a conditional statement that:
#Prints "String Detected" if value is a string.
#Prints "Integer Detected" if value is an integer.
#Prints "Unknown Type" for any other type.

valid_ids = [101, 102, 103]
valid_user_id =105

if valid_user_id in valid_ids:
    print('access granted')
else:
    print('access denied')

car=30

if isinstance(car ,int):
    print('interger detected')
elif  isinstance(car,str):
    print('string detected')
else:
    print('unknown type')

#Write a Python program that checks if a variable student_score is 
# greater than 90. If true, check if the attendance is greater than 80. If both conditions are true, print "Excellent student", otherwise print 
# "Good score, but attendance needs improvement"

student_score=98
attendance=82
if student_score>=90:
    if True:
        print('proceed')
    
    if attendance>=80:
        if True:
            print('proceed')
    else:
         print('excellent score but improve on attendance')

    if student_score>=90 and attendance>=80:
        print('excellent student')
  
      
else:
    print('good score, but attendance needs improvement')
          



