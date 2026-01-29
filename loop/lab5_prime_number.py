def list_prime(num):
    prime = []
    for n in range(2, num + 1):
        count = 0
        for k in range(2, n):
            if (n % k == 0):
                count += 1
        if count == 0:
            prime.append(n)
    return prime
def main():
    print(list_prime(13))
main()


