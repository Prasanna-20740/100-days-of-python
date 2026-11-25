name = input("Enter Your Name :")

mark1 = int(input("Enter The Tamil Mark :"))
mark2 = int(input("Enter The English Mark :"))
mark3 = int(input("Enter The Maths Mark :"))
mark4 = int(input("Enter The Science Mark :"))
mark5 = int(input("Enter The Social Mark :"))

total = mark1 + mark2 + mark3 + mark4 + mark5

average = total / 5

percentage = (total / 500) * 100

if (mark1 >= 35 and mark2 >=35 and mark3 >= 35 and mark4 >= 35 and mark5 >= 35):
    result = "Pass"
else:
    result = "Fail"

print ("Student Name :", name)
print ("Total Marks :", total)
print ("Average :", average)
print ("Percentage :", percentage)
print("result :",result)
