num = int(input("Enter a number"))
numbers = []
reversenum=[]
count = 0
while num != 0:
    numbers.append(num)
    count += 1
    num = int(input("Enter a number"))
for i in range(count-1,-1,-1):
    reversenum.append(numbers[i-count])
print(reversenum)