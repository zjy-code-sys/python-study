class Animal:
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        print("汪汪汪")


class Cat(Animal):
    def speak(self):
        print("喵喵喵")


# 多态
def animal_speak(a):
    a.speak()


dog = Dog()
cat = Cat()
animal_speak(dog)
animal_speak(cat)
