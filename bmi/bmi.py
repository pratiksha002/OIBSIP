a = float(input("ENTER YOUR WEIGHT IN KILOGRAMS:"))
b = float(input("ENTER YOUR HEIGHT IN METERS:"))
bmi = a/(b**2)
print("YOUR BMI IS:", bmi)
if bmi < 18.5:
    print("YOU ARE UNDERWEIGHT")
elif bmi < 25:
    print("YOU HAVE A NORMAL WEIGHT")
elif bmi < 30:
    print("YOU ARE OVERWEIGHT")
else:
    print("OBESE")
