class Address:
    def _init_(self, number, street, town, post_code):
        self.number = number
        self.street = street
        self.town = town
        self.post_code = post_code

    def get_number(self):
        return self.number

    def set_number(self, value):
        self.__number = value

    def get_street(self):
        return self.street

    def set_street(self, value):
        self.street = value

    def get_town(self):
        return self.town

    def set_town(self, value):
        self.town = value

    def get_post_code(self):
        return self.post_code

    def set_post_code(self, value):
        self.post_code = value

    def change_address(self, new_address):
        self.number = new_address.number
        self.street = new_address.street
        self.town = new_address.town
        self.post_code = new_address.post_code

    def _str_(self):
        return f"{self.number},{self.street},{self.town},{self.post_code}"

class Customer:
    def _init_(self, cID, first_name, second_name, address, balance):
        self.cID = cID
        self.first_name = first_name
        self.second_name = second_name
        self.address = address
        self.balance = balance

    def get_cID(self):
        return self.cID

    def set_cID(self, c_id):
        self.cID = c_id

    def get_first_name(self):
        return self.first_name

    def set_first_name(self, f_name):
        self.first_name = f_name

    def get_second_name(self):
        return self.second_name

    def set_second_name(self, s_name):
        self.second_name = s_name

    def get_address(self):
        return self.address

    def set_address(self, addObj):
        self.address = addObj

    def get_balance(self):
        return self.balance

    def set_balance(self, value):
        self.balance = value

    def deposit(self, value):
        self.balance += value

    def withdraw(self, value):
        self.balance -= value

    def check_balance(self):
        return self.balance

def new_customer():
    cid = int(input("Enter customer id number: "))
    f_name = input("Enter first name: ")
    s_name = input("Enter second name: ")
    address = input("Enter address (number, street, town, postCode): ")
    while len(address.split(',')) != 4:
        address = input("Please re-enter address (number, street, town, postCode): ")
    a = address.split(',')
    b = Address(a[0], a[1], a[2], a[3])
    balance = float(input("Enter balance: "))
    return Customer(cid, f_name, s_name, b, balance)
c = new_customer()
print(c.get_cID())
print(c.get_first_name())
print(c.get_second_name())
print(c.get_address()._str_())
print(c.get_balance())