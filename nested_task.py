#Write a program that:
#Takes a transaction amount and account type ("Standard" or "Premium") as input.
#If the account type is "Standard":
#Check if the amount is above 500:
#If it is, print "Transaction exceeds the limit for Standard accounts."
#If not, print "Transaction approved."
#If the account type is "Premium":
#Check if the amount is above 1,000:
#If it is, print "Transaction exceeds the limit for Premium accounts."
#If not, print "Transaction approved."
#Otherwise “Wrong account type”

acount_type=input('Is your account standard or premium').lower().strip()
if acount_type=='standard':
        amount=input('enter amount')
        amount=float(amount)
        if amount>=500:
            print('Transaction exceeds the limit for standard account')
    
        else:
            print('Transaction approved')
elif acount_type=='premium':
        amount=input('enter amount')
        amount=float(amount)
        if amount>=1000:
            print('Transaction exceeds the limit for Premium accounts')
        else:
            print('transaction approved')
else:
    print('wrong account type')


#Given x = 7 and y = 14, write nested conditional statements that print:
#"x and y are both even" if both x and y are even numbers.
#"Only y is even" if only y is even.
#"Neither x nor y are even" if both are odd.

x=7
y=14
x%2==0
y%2==0

if x%2==0 and y%2==0:
     print('both x and y are even numbers')
 
elif x%2==0:
      print('only x is even number')
 
elif y% 2==0:
      print('only y is even number')
else:
     print('neither x nor y are even')





    #


