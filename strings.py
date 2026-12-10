first_name="allan"
second_name="gikai"

full_name=first_name+" "+second_name
print(full_name)
print(type(first_name)
)

#indexing
my_name="techcamp_kenya"
print(my_name[0])
#display k
print(my_name[-5])

#slicing[start_index:end_index=1]
print(my_name[0:4])
#kenya
print(my_name[9:14])
print(my_name[4:8])
#len
print(len(my_name))

#string methods

text="     I_am_a_student     "
print(text.title())
text=text.strip()
print(text)


print(text.split())

email="allangikai2@gmail.com"

email=email.split("@")

print(email)


full_name="    tecHCamp KenYa  "

#clean to "Techcamp Kemya"
full_name=full_name.lower()
print(full_name)

full_name=full_name.title()
print(full_name)
full_name=full_name.strip()

print(full_name)


text5="Python Programmimg"
print(text5.find("p"))

print(text5.count('o'))
