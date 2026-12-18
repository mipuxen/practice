# * 34-dars - OBJECTLAR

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


print("===== Error handling system =====")

car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print("passed here")
    # a = car_dict.speed
    # result = car_dict["origin"]
    # print("result:", result)
# except KeyError as err:
#     print("No origin state property found", err)
# except AttributeError as err:
#     print("No speed found", err)
except Exception as error:
    print("general error:", error)

else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")

# xatolari turi umuman qiziq bolmasa exception orqali hamma xaton bittada ushlab beradi.
# General error ushlash - except Exception as error; print("general error:", error)
# shu uslubda hamma xatolari ushlab olish mumkin.
