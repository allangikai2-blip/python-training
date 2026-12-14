fruits={'mango','apple','strawberry','banana','apple'}
print(fruits)
print(type(fruits))
print('oranges'in fruits)

#sets methods
#add(x)
fruits.add('lemon')
print(fruits)

#update[iterable]
fruits.update(['cherry','grapes'])
print(fruits)
#remove(item)

fruits.remove('apple')
print(fruits)

#dicard(item)
#clear()
fruits.clear()
print(fruits)

#days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)
days.remove('friday')
days.remove('sunday')
print(days)
days.update(['friday','sunday'])
print(days)