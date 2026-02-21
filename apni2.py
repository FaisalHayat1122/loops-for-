#loop in Python
#-by default stop value is if i in range(5)
#-by default start value is if i in range(1,5)
#-by default gapping value is your suggestion i in range(1,10,2)
#-while -> repeated
#-for -> step by step

#for i in range(1,10):
#    print(i)
    
#for i in range(1,10,2):
#    print(i)
    
    
#num1=int(input("Enter your number"))
#for i in range(1,11):
#    print(f"{num1}X{i} = {i*num1}")

#===================Task Now============================

# True:
#    num1=int(input("Enter a number which you want:"))
#    for i in range(1,11):
#        print(f"{num1}X{i}={i*num1}")
#    rerun=int(input("Do you want another Table...? \nPress 1 for:Yes.\nPress 2 for:No \n"))
#    if rerun==1:
#        continue
#    else:
#        print("Thank You!")
#        break

print("===>Telling Numbers<===")
while True:
    num1 = "Even hai"
    num2 = "Odd hai"
    num3 = "Good Bye"
    for i in range (1):
        print("You")
    rerun = int(input("For Another Number:\npress:1 for stop. \nPress:2 for Yes. \nPress:3 for No"))
    if rerun==10:
        continue
    else:
        print("Thank You")
        break
        















