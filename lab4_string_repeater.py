def repeat(string,num):
    final=string
    for j in range(1,num):
        final=final+string
    return final
def main():
    print(repeat('Hi',3))
main()
    