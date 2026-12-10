

name='   John .'
name=name.lstrip()
print(name)
name=name.replace('.','')
print(name)
name=name.rstrip()
print(name)
first_name=name.lower()

#Slice the below string to get you the resulting sentence:
#sentence_one = “The Dog Breed is German Shepherd” only display “Breed is German”
#sentence_two = “Defeats for the Clinton forces, this was her moment of triumph” only display “Clinton forces”
sentence_one='the dog breed is german sherpherd'
print(sentence_one[8])
print (sentence_one[22])

print(sentence_one[8:23])

sentence_two = 'Defeats for the Clinton forces, this was her moment of triumph'
sentence_two=sentence_two.replace(",","")
print(sentence_two[16:31])


sentence_three='The lazt dog;ran so fast; it hit the wall'
print(len(sentence_three))
result=(sentence_three.split(';'))
print(result)
print(len(result))

#first_name="  Joh.n"  last_name="   Do,e" Clean up and display Full name i.e John Doe


first_name='   Joh.n'
last_name="   Do,e"
first_name=first_name.replace('.','')
first_name=first_name.lstrip()
print(first_name)
last_name=last_name.replace(',','')
last_name=last_name.lstrip()
print(last_name)

full_name=first_name+' '+last_name
print(full_name)

#Having the string r = '["E","W","C"]' #Manipulate it to display EWC
r='["E","W","C"]'

r=r.replace(',','')
r=r.replace('""','')
r=r.replace('[','')
r=r.replace(']','')


print(r)
            
