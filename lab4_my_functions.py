def greeting():
    print("we are doing lab 2 this weeks.")
def greeting2(name):
    print("i hope you are doing fine, {0}.".format(name))
def add(num1, num2):
    s= num1 + num2
    return s
def call_division(num1, num2):
    result = num1/num2
    formated_float="{:.2f}".format(result)
    print(str(num1) +  " divided by " + str(num2) + " is " + str(formated_float))
    return(result)
def main():
    greeting()
    greeting2("mate")
    print(add(2,4))
    call_division(5,2)
main()    