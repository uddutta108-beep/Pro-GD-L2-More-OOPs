class Cat():
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

    def show_detail(self):
        print("The details of tha cat is:")
        print("Name : ",self.name)
        print("Age : ",self.age)
        print("Breed : ",self.breed)

c1 = Cat("bob", 4, "Maine Coon")
c1.show_detail()

c2 = Cat("josh", 6, "Ragdoll")
c2.show_detail()