fruits=("Apple", 'pineapples', 'guava','grapes','banana')
print(fruits)
print(type(fruits))
print(fruits[3])
print(fruits[1:4])
#convert to list using lists()

fruits=list(fruits)

print(fruits)
print(type(fruits))
      
#modifying

fruits[4]='lemon'
print(fruits)

#convert to a tuple using the tuple()
fruits=tuple(fruits)
print(fruits)
print(type(fruits))

#watermelon at the end

fruits=list(fruits)

fruits.append('watermelon')
print(fruits)
fruits=tuple(fruits)

days=("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")
print(days[2])
print(len(days))

days=list(days)
days[3]='Thur'

print(days)
days=tuple(days)
print(type(days))
