class BMI:
    def __init__(self):
        self.__weight = 0  # in kilograms
        self.__height = 0  # in meters
    
    def set_weight(self, weight):
        if weight <= 0:
            raise ValueError("Weight must be positive.")
        self.__weight = weight
    
    def set_height(self, height):
        if height <= 0:
            raise ValueError("Height must be positive.")
        self.__height = height
    
    def __cal_bmi(self):
        """
        Calculate the Body Mass Index (BMI) using the formula:
        BMI = weight (kg) / (height (m) ** 2)
        """
        if self.__height <= 0:
            raise ValueError("Height must be positive.")
        if self.__weight <= 0:
            raise ValueError("Weight must be positive.")
        
        return self.__weight / (self.__height ** 2)
    
    def display_bmi(self):
        """
        Display the calculated BMI with two decimal places.
        """
        bmi = self.__cal_bmi()
        print("BMI is {:.2f}".format(bmi))

# Example usage:
person_bmi = BMI()
person_bmi.set_weight(65)  # in kilograms
person_bmi.set_height(1.36)  # in meters

person_bmi.display_bmi()