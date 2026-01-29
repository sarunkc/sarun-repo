def ptint_factors(number):
    print(f"factos of (number)are:")
    for k in range(1, number+1):
     if number % k==0:
        print(k)
ptint_factors(20)