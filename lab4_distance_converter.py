def convert (miles):
    kilometer = 0.6214*miles
    num = "{:.2f}". format (kilometer)
    return num
def main():
    miles=int(input("Distance in kilometers: "))
    print(convert(miles))
main()