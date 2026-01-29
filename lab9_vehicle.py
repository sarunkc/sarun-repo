class Vehicle:
    def __init__(self, make, model):
        self._make = make
        self._model = model
        self.__state = "stopped"

    def move(self):
        print("I am moving!")
        self.__state = "moving"

    def stop(self):
        print("I am stopped now.")
        self.__state = "stopped"

    def get_make(self):
        return self._make

    def get_model(self):
        return self._model

    def get_state(self):
        return self.__state

    def __str__(self):
        return f"{self.get_make()} {self.get_model()} is {self.get_state()}."

class Bus(Vehicle):
    def __init__(self, make, model, decks):
        super().__init__(make, model)
        self._decks_no = decks
        self.__route = ["New Street", "Bullring", "Moor Street", "BCU"]
        self.__current_stop = 0

    def get_route(self):
        return " - ".join(self.__route)

    def move(self):
        if self.__current_stop == len (self.__route) - 1:
            print("I am finished for today!")
        else:
            previous_stop = self.__route[self.__current_stop]
            next_stop = self.__route[self.__current_stop + 1]
            print(f"The bus was at the {previous_stop} and is moving to {next_stop}.")
            self.__current_stop += 1
            self._Vehicle__state = next_stop

    def stop(self):
        print("I am a non-stop bus.")

class Car(Vehicle):
    def __init__(self, make, model, doors):
        super().__init__(make, model)
        self._doors_no = doors

    def set_doors_no(self, number):
        self._doors_no = number

    def get_doors_no(self):
        return self._doors_no

    def __str__(self):
        return f"{self.get_make()} {self.get_model()} with {self.get_doors_no()} doors is {self.get_state()}"


def main():
    v1 = Vehicle("Tesla", "ZS")
    print(v1)
    v1.move()
    print(v1)
    v1.stop()
    print(v1)

    b = Bus("AC", "Routeking", 2)
    b.move()
    print(b)
    print(
        f"{b.get_make()} {b.get_model()} has {b._decks_no} decks. It's {b.get_state()}."
    )
    c = Car("Ford", "Focus", 5)
    c.move()
    print(c)


if __name__ == "__main__":
    main()