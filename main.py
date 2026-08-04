'''

"r" : Read a file
"w" : write a file
"a" : append a file
"x": create a new file
"r+" : read + Write a file
"w+" : write + Read a file
"a+": append and Read





file = open("Students.txt", "r")

print(file.readlines())

file.close()


#Loop through the file content

f = open("Students.txt", "r")

for l in f:
    print(l.strip())
file.close()

#in with we dont need to write file.close() the reason is when with block ends it automatically closes the statment
with open("Students.txt", "r") as f1:
    print(f1.read())





name = input("Enter Students name : ")

with open("Students.txt", "a") as f:
    f.write(name + "\n")

print("Student Successfully Created", name)

'''








#Write

with open("SumanfromASnotherplace.txt", "w") as f1:
    f1.write("I am from AnotherPlace")
    f1.close()

with open("SumanfromASnotherplace.txt", "w") as f2:
    f2.write("Hey i am not from AnotherPlace\n")
    f2.write("I am from Canada\n")


Suman_details = ["Suman\n", "Cananda\n", "23\n", "Mathematicin\n"]

with open("suman.txt", "w") as f4:
    f4.writelines(Suman_details)


#






