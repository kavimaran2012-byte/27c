class parrot:
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age
eagle = parrot("Eagle", 10)
dragon = parrot("Dragon", 1000)

print("Eagle is a {}".format(eagle.species))
print("Dragon is a {}".format(dragon.species))

print("{} is {} years old".format(eagle.name, eagle.age))   
print("{} is {} years old".format(dragon.name, dragon.age)) 