year=int(input("enter a year:"))
mod1 = year%400
mod2 = year%100
mod3 = year%4
if mod1==0 or mod3==0 :
    print("LEAP YEAR")
else:

    print("NOT A LEAP YEAR")



