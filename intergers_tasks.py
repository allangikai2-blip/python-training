#Convert a float to an integer with an inbuilt function in Python
#temp = 56.8926 to 57
temp=56.8926
temp2=round(temp,0)
print(temp2)
temp3=int(temp2)
print(type(temp3))


#Convert the float below to give the results as follows
#temp = 56.8926 to 56.89 

temp=56.8926
temp1=round(temp,2)
print(temp1)


#Convert the float below to give the results as follows
#temp = 56.8926 to 56.893 
temp=56.8926
temp1=round(temp,3)

print(temp1)

#Convert the float below to give the results as follows
#temp=56.8926 to 8.926 

temp=56.8926
temp3=str(temp)
temp4=temp3[4:7]
temp5=temp3[3]
temp6=temp5+'.'+temp4
temp6=float(temp6)

print(type(temp6))
print(temp6)


