class Dog:

    species = "Canis familiaris"

    def __init__(self, name, breed):

        self.name = name
        self.breed = breed

    def display_details(self):
        
        print(f"Name: {self.name}")
        print(f"Breed: {self.breed}")
        
        print(f"Species: {self.species}")
        print("-" * 20)


dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "German Shepherd")


print("Dog 1 Details:")
dog1.display_details()

print("Dog 2 Details:")
dog2.display_details()


print(f"Accessing class variable directly: {Dog.species}")