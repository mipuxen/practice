# 33-dars FUNCTIONLAR

# Darsimiz rejasi
# 1. Functoinlarning Define va call jarayonlari
# 2. Parametr va Argument
# 3. Keywoard va Default argumentlar
# 4. Functionlarning Scope tushunchasini o'rganamiz  #


''' FUNCTIONS 
(1) DEFINE vs CALL
(2) Parameter va Argument
(3) Keyword & default arguments
(4) Scope
'''

print("========DEFINE (parametr) vs CALL (argument)========")
# build in functions > print() type()
# Function - reusable block of code
# Insted of block {} in java, Pythn usese indentation


# DEFINE- build | Parametr
# DEFINE - build / aniqlash - yaratish
def greet(a):
    print(f"How do you do, {a}")   # 4 spaces indent


def greeting(b):
    print("greeting is excuted")
    return f"Hi {b}"


# CALL - execute / chaqirish - ishga tushirish | argument
result1 = greet("Bruce")
print("result1:", result1)

result2 = greeting("Justin")
print("result2:", result2)
