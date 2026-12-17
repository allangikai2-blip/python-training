citizenship=input('Are you a kenya citizen/immigrant').lower().strip()
age=input('enter your age')
age=int(age)

if age>=18:
    register=input('Are you a registered voter yes/no').lower().strip()
    if register=='yes':
        print('you are eligible to vote')
    else:
        print('you are not eligible to vote because you are not a registered voter')
else:
    print('you are eligible to vote because you are not a above the age of 18')


#eligible to drive

age=input('enter your age')
age=int(age)

if age>=18:
    license=input('do you have your license yes/no').strip().lower()
    if license=='yes':
        print('eligible to drive')
    else:
        print('not eligible to drive')
else:
    print('to young to drive')







#Write a program that:
# = > Takes the user's credit score and annual income as input.
# =>If the credit score is above 700, check if the income is above 50,000:
# =>If both conditions are met, print "Loan approved."
# =>If only the credit score is high, print "Income requirement not met."
# =>If the credit score is below 700, print "Credit score too low."


credit_score=input("what is your credit score ")
credit_score=float(credit_score)


if credit_score>=700:
    annual_income=input('what is your annual score').strip()
    annual_income=float(annual_income)
    if annual_income>=50000:
        
        print('loan approved')
    else:
        print('annual income not met')
else:
    print('credit score too low')

    




