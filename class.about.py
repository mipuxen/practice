print("====CLASS LEARN START===")

'''CLASS 

(1) What is class
(2) ordinary vs static properties
(3) special methods

'''

print("==== What is class ===")
# class - blueprint for object creation!
# structure > state constructure method


class Person():
    # state
    message = "class state property"

    # constructure
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says: How do you do!")

    def say_age(self):
        print(f"{self.name} says I am at the age of {self.age}!")

    @classmethod
    def explain(cls):
        print("static method property executed!")


person1 = Person("Justin", 28)
person2 = Person("Martin", 35)
person3 = Person("Bruce", 24)

# ordinary state
print("person1.name:", person1.name)
print("person2.name:", person2.name)
print("person3.name:", person3.name)

# ordinary method
person1.introduce()
person2.say_age()

print("==== ordinary vs static properties ===")
# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()
