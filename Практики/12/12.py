# Блок А — задача 4 (сумма цифр числа)

def digit_sum(x):
    if x < 10:
        return x
    return x % 10 + digit_sum(x // 10)


print("Блок А")
print("Введите целое неотрицательное число для вычисления суммы его цифр:")
n = int(input())

print("Сумма цифр введённого числа:")
print(digit_sum(n))


# Блок Б — задача 1 (поиск максимального числа в последовательности)

def max_sequence():
    print("Введите целое число (0 — завершение ввода):")
    value = int(input())
    if value == 0:
        return 0
    current_max = max_sequence()
    return value if value > current_max else current_max


print("Блок Б")
print("Вводите целые числа. Для завершения введите 0.")
print("Максимальное число из введённой последовательности:")
print(max_sequence())
