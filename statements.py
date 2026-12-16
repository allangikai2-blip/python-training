#if else statement
if 20>80:
    print('20 is greater')
else:
    print("20 is less than")

password='admin 12'
correct_password='admin 2'

if correct_password==password:
    print('access granted')
else:
    print('access denied')

# check if a variable temperature is above 30 print too hot otherwise print normal temperature
temperature=40
if temperature>30:
    print('too hot')
else:
    print('normal temperature')

#if elif else

age=25
if age>=60:
    print('old')
elif age>=25:
    print('adult')
elif age>=14:
    print("teenager")
else:
    print('child')
#check if a variable temperature is above 40 print too hot,temperature above 25 print normal temperature , temperatute above 15 print warm temperature otherwise cold temperature

temperature=25
if temperature>=40:
    print('too hot')
elif temperature>=25:
    print('normal temperature')
elif temperature>=15:
    print('warm temperature')
else:
    print('cold temperatue')

