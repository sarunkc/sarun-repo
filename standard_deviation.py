a=9 
b=18
c=12
d=33
e=10
u = (a + b + c + d + e) / 5
sq1 = (a - u) ** 2
sq2 = (b - u) ** 2
sq3 = (c - u) ** 2
sq4 = (d - u) ** 2
sq5 = (e - u) ** 2

sq_total = sq1 + sq2 + sq3 + sq4 + sq5
variance = sq_total / 5
sd=variance**(1/2)
print("The standard deviation is:",sd )