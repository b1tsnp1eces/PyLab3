x = str(input())
y = x.split()
z = [
    word for word in y if "жы" in word.lower() or "шы" in word.lower()
]
if z:
    print(z)
else:
    print("Ошибка")