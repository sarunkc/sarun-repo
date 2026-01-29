print("......WELCOME......")

full_marks = float(input("enter your full marks"))
pass_marks = float(input("enter your pass marks "))
math = float(input("enter your math score "))
english = float(input("eneter your english score "))
science = float(input("eneter your science score "))
print("\n----result----")
total = math + english + science
avg = total/3
print(avg)

if avg>=80 :
    print("Distinction : Distinction")
elif avg<=80 and avg>=70:
    print("First Division ")
elif avg<70 and avg>=60:
    print("Second division")
elif avg<60 and avg>=50:
    print("Third division")
elif avg>=40 and avg<50  :
    print("Pass")
elif avg< 40:
   print("failed")
if math<=40:
  print("failed in maths")
if english<40:
  print("failed in english")
if science<40:
  print("failed in science")
  



    










