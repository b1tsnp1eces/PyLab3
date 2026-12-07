x = str(input("Введите предложение: "))
y = "й"
z = x.rfind("и") + 1
if z == 0 :
    print("Вставка невозможна")
else :
    print(x[:z] + y + x[z:])