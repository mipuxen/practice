print("Hello World!")


def reverse(word):
    a = list(word)
    a.reverse()
    b = "".join(a)
    return f"{word} so`zni teskarisi {b}"


print(reverse("hello"))
print(reverse("Bruce"))
print(reverse("Alex"))
print(reverse("Rafael"))


# 32 - Primitive variablelar
# DARSIMIZ REJASI
# Pythonning o`ziga xos jozibasi haqida
# Numberlarni o`rganamiz`
# String haqida mushohada qilamiz
# Booleanlarni o`rganamiz#

# Dunder __builtins__, __init__
message = "Python: Everything is Object"
print(message)

result = type(message)
print("result:", result)

'''In Python, there are builtin tools:
(1) TYPE > int float str list dict
(2) FUNCTIONS > print() len() input() type() str() int()
(3) CONSTANTS > True False None
'''

print(dir(__builtins__))
