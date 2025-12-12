class vehicle:

    def __init__(slef, max_speed, mileage):

        self.max_speed = max_speed
        self.mileage = mileage

modelX = vehicle(240, 18)

print("Model max speed:", modelX.max_speed)
print("Model Mileage:", modelX.mileage)
