# * 34-dars - OBJECTLAT

''' OBJECTS 
(1)  What is Object 
(2) Iterable objects & Range
(3 DICTIONARY
(4)ERROR handling system
  '''

import array  # package/ module
import math  # package
from math import ceil
print("=======What is object =====")

# * An Object has state and method properties
# * Everything is object in Python

print(type('Hello World'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# * Paradigms > Functional Programming & OOP
# * OOP 4 CONCEPTS > Abstraction | Encapsulation | Inheritance | Polymorphism
result1 = math.ceil(97.7)  # call
print("result1", result1)

result2 = ceil(98.7)
print("result2", result2)
