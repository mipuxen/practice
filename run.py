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
