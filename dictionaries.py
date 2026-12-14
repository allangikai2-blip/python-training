student={
    'name':'Alex',
    'id':45678536,
    'age':22,
    'city':"nairobi"

}

print(student)
print(type(student))
print(student['name'])

#add
student["state"]="kenya"
print(student)
#update
student['age']=40
print(student)

#add occupation

#update name

student['occupation']='urban planner'
print(student)

student['name']='ngugi'
print(student)
#del to delete

del student['name']
print(student)
student['name']='allan'
print(student)
#keys() displays a list of all keys

print(student.keys())

# values() displays a list of all values

print(student.values())

#items() displays a list of each property
print(student.items())

#.get (key) used to display a value

print(student.get('age'))

#clear
student.clear()
print(student)

