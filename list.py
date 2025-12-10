
print("finding the least string")

names =[]


for n in range(0,10):

 name= input("Enter a string")


 names.append(name)


 # control 

small = names[0]

for i in range(1, 10):
    if len(names[i]) < len(small):
        small = names[i]

print("The least string on the list:", small)

    