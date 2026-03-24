# 4.3
year = int(input("Введите год: "))

visokosn = False

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            visokosn = True
    else:
        visokosn = True

if visokosn:
    print(f"Год {year} - високосный")
else:
    print("Этот год не високосный")