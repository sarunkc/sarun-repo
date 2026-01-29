def feet_to_inches(feet):
    inch=feet/12
    inches="{:.2f}". format(inch)
    return inches
def main():
    feet=int(input("Enter feet: "))
    print(feet_to_inches(feet))
main()
