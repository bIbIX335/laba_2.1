def a_plus_b(a, b):
    return a + b

try:
    a = float(input("Число a: "))
    b = float(input("Число b: "))
except ValueError:
    print("Введите ЧИСЛА")

print(f"Сумма чисел a и b: {a_plus_b(a, b)}")