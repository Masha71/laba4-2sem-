# 4.2
place = int(input("Введите номер места: "))

if place < 1 or place > 54:
    print("Такого места не существует!")
else:
    if place <= 36:

        if place % 2 == 1:
            print("Нижнее место в купе")
        else:
            print("Верхнее место в купе")
    else:

        if place % 2 == 1:
            print("Нижнее боковое место")
        else:
            print("Верхнее боковое место")