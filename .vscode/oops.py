# Create a class
class person:

# Constructor
    def __init__(self, name, age):

# self.name = name
        self.name = name
        self.age = age

# Create a method
    def get_age(self):
        return self.age    

# Create an object
p1=person("Atharv", 36)

# Access the name
p_name = p1.name
print("name =",p_name)

# Access the age
p_age = p1.get_age()
print("age =",p_age)