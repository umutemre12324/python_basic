print("displaying average max name and high score")

student={}

for i in range(1,10):
    
    
   name=input("enter name")

   note=int(input("enter note"))

   student[name]=note

print("/n",student)


max_name=max(student, key=student.get)
max_score=student[max_name]

average=sum(student.values()) / len(student)

print("max name:",max_name)
print("high score:",max_score)
print("average:",average)