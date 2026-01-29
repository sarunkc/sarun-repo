import firstsixletters
f = open(r"C:\Users\anils\Downloads\what_is_python.txt", "r")
g = f.readline()
count = 0
for z in range(7):
    a = g.split(" ")

    for i in range(len(a)):
        if firstsixletters.first_6(a[i]).upper() == "PYTHON":
            count += 1
    g = f.readline()
print(count)

f.close()