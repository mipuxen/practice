print("===== Iterable Object & RANGE ======")
# * Iterable objects > String, dict, tupe, list, map, filter

range_obj = range(3)  # [0, 3] 0-2gacha degani
print("range_obj:", range_obj)

text = "MIT"
for letter in text:
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"the element: {ele}")


print("===== DICTIONARY ======")
# * Dictionary is JSON object
# gullik qovusga json formatda propertylarni kiritamiz
person = {"name": "Bruce", "age": 25, "single": True}
# *dict koproq ishlatiladi
person_obj = dict(name="Bruce", age=25, single=True)
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

# * Dict propertysini key orqali olishimiz mumkin
# name = person_obj["name"]
# print("name:", name)

# name2 = person_obj["hobby"]
# print("name2:", name2)  # javob: none kelmadi endi yoq
# * endi METHOD: get() foydalanib yoq malumotni olish agar yoq bolsa nol raqam chiqsin deya olamiz

name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)  # none orniga nol deb chiqdi
print(f"the name: {name}, hobby: {hobby} and balance: {balance}")

# del operator bizga kerak bolmagan key valueni o`chirib beradi
del person_obj["single"]
for key in person_obj:
    print(f"the key: > value {key}")

# del ishlatganimiz uchun "single value chiqmadi"
