# import random
# import my_module
#
# random_integer = random.randint(1, 10)
# print(random_integer)
#
# # random number 0 to 5
# random_float = random.random() * 5
# print(random_float)
#
# love_score = random.randint(1, 100)
# print(f"Your love score is {love_score}")
#
# # print(my_module.pi)

#LIST

state_of_DRC = ["Kinshasa", "BUNIA", "GOMA", "BUTEMBO", "KATANGA", "BENI"]

#Affichage positif
print(state_of_DRC[0])

#We cane also do
print(state_of_DRC[-1])

#change items from Lists
state_of_DRC[0] = "LUBUMBASHI"
print(state_of_DRC)

#How to add items at the end of list
state_of_DRC.append("KINSHASA")
print(state_of_DRC)

#how to add many items in the liste
state_of_DRC.extend(["ARGENTINE", "PARIS"])
print(state_of_DRC)