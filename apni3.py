end=int(input("Enter a litre of petrol you want:"))
end=end+1
for i in range(1,end+1):
     print(f"{i} Litre of petrol")
   
#odd number:

for i in range(1,20,2):
     print(i)
   
   
#even numbers:
for i in range(2,20,2):
     print(i)


veg=["tomato","bringal","potato","lady finger","cucumber","chilli"]

for i in veg[0:4:2]:
     print(i)

name=input("Enter your name:")

for i in name:
     print(i)

start=int(input("Enter start value:"))
end=int(input("Enter end value:"))
for i in range(start,end):
     print(i)

#Enrollment section
# batch
# roll
# courseno#
# classcode
# enrollmentno#
batch=int(input("Which batch you're creating a package:"))
std=int(input(f"How many student are enrolled in this {batch}?:"))
#roll=
enroll=input("Enter a unique enrollment code:")

for i in range(1,std+1):
    print(f"\n Here are the roll numbers generated for {std} students \nstudent no# {i}-{batch}-{enroll}")