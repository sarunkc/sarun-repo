que_1 = input("what is your name ? ")
print(que_1)
que_2 = float(input("what is your weight in kilo ? ") )
print(que_2)
que_3 = float(input("what is your height in metre ? ") )
print(que_3)
BMI = que_2 / (que_3 * que_3)
print("BMI= " , BMI)
if BMI<=18.5:
    print("you are underweight")
elif BMI<=18.5:
    print("you are healthy")
elif BMI<=25.9:
    print("you are overweight")
elif BMI>=30:
    print("you are obese")


S
