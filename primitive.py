print("========== Number ==========")
# in JAVA, variable is a name of storage location
# in Python, variable is named reference!

count = 100
count_type = type(count)
print("count:", count, count_type)

# Yaxshiroq usul: format string
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)


print("========== String ==========")
# METHODS: upper() lower() title() find() replace()

course = "AI Python Fullstack"
result3 = type(course)
print(f"the result: (1) {result3}")

result = course.title()
print(f"the result: (2) {result}")

# course. orqali method tekshirishimiz mumkin

result = course.upper()  # yozuvni katta harfda chqiarib beryapti
print(f"the result: (3) {result}")


# alishtirish lekin avvalgi nomi o`zgarmaydi
# Agar o`zgartirmoqchi bo`lsak result emas course o`ziga tenglab yozsak o`zgarishi mumkin
result = course.replace("Fullstack", "Masterclass")
print(f"the result: (4) {result}")
print(course)


print("========== Boolean ==========")
