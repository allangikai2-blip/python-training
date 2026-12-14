#create a new file list_task.py
# trainees = ["John", [2, ["James","Mary"]]]
# Display 2 from the list.
# Output James  from the list.
# Using a method add 56 at the end of the list.
# Using a method add the name Mike between James and Mary
# Change the value of 2 to 8
# Remove John and Mary from the list.
# Using a function, determine the length of the list

trainees=["John", [2, ["James","Mary"]]]
print(type(trainees))
print(len(trainees))
print(trainees[1][0])
print(trainees[1][1][0])
print(trainees[1][1][1])

trainees_1=trainees.append("56")
trainees[1][1].insert(1,"Mike")

trainees[1][0]=8
trainees.remove("John")
trainees[0][1].pop(2)


print(trainees)
print(len(trainees))





