# Name: Harrison Scgalski
# File Name: VehicleInformationProgram.py
# Description: This application will take user inputs for vehicle information storing it in its attributes in the respected class then outputting it in a clear readable format.


class Vehicle():                   # Super Class "Vehicle" Containing parameter for vehicle type
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type
class Automobile(Vehicle):         # Class "Automobile" inheriting from "Vehicle" containing parameters for year, make, model, doors, and roof.
    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof
    def display_info(self):
        print("\n--Vehicle Information Report--\n")
        print("Vehicle type: {}\nYear: {}\nMake: {}\nModel: {}\nNumber of doors: {}\nType of roof: {}".format(self.vehicle_type, self.year, self.make, self.model, self.doors, self.roof))
        print("\n--End of Vehicle Report--")
def main():                        # Main program to collect user inputs for vehicle information.
    vehicle_type = input("Please enter vehicle type(Example: Car):\n")
    print("\n--Please enter vehicle information in following questions--\n")
    year = input("Please enter vehicle year:\n")
    make = input("Please enter vehicle make:\n")
    model = input("Please enter model of vehicle:\n")
    doors = input("Please enter number of doors(2 or 4):\n")
    roof = input("Please enter style of roof(Sunroof or Solid):\n")
    user_vehicle = Automobile(vehicle_type, year, make, model, doors, roof)
    user_vehicle.display_info()
if __name__ == "__main__":
    main()
