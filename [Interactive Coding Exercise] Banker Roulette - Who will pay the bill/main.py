import random

name_string = input("Give me everybody's names, separated by a comma: ")
names = name_string.split(",")

#get total number of items in list
names_items = len(names)
random_choice = random.randint(0, names_items - 1)
person_who_will_pay = names[random_choice]

# #or
# person_who_pay = random.choice(names)
# print(person_who_pay)

print(person_who_will_pay + " is going to buy the meal today")




# bill = random.choice(names)
# print(f"{bill} is going to buy the meal today")
