weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in m: "))
bmi = weight/((height)*(height))
if bmi < 18.5:
    print("You are underweight")
elif bmi >= 18.5 and bmi <= 24.9:
    print("You have a healthy weight")
elif bmi >= 30 and bmi <= 34.9:
    print("You have class 1 obesity")
elif bmi >= 35 and bmi <= 39.9:
    print("You have class 2 obesity")
else:
    print("You have class 3 obesity")

