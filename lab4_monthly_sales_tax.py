def syale(sale):
    local_sales =sale*0.025
    state_sales_tax =sale*0.5
    total_sales=local_sales+state_sales_tax
    final="local sales tax: {:.2f}\nstate sales tax: {:.2f}\ntotal sales tax: {:.2f}".format(local_sales,state_sales_tax,total_sales)
    return final
def main():
    sale=int(input("Enter sales amount: "))
    print(syale(sale))
main()