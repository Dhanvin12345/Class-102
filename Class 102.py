a = 12
b = 13
c = 7
d = 0

if a<b or b<c:
    print("I am using or gate")
if a<b and b>c:
    print("I am using and gate")
if not d:
    print("I am using not gate")
a = 10
b = 12
c = 12

print(a!=b)
print(b!=c)
d = "Dhanvin"
e = "Python"

if d!=e:
    print("Both are different")

if (a==10)!=(b==4):
    print("We are using not equal to gate") 

height = float(input("Enter your height in m: "))
weight = float(input("Enter your weight in kg: "))

BMI = weight/height**2

print("Your BMI is", BMI)

if BMI<=18.4:
    print("You are undrerweight")
elif BMI<=24.9:
    print("You are healthy")
elif BMI<=29.9:
    print("You are overweight")
elif BMI<=34.9:
    print("You are severely overweight")
elif BMI<=39.9:
    print("You are obese")
else:
    print("You are severely obese")