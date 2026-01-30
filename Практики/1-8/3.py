x1 = float(input())
x2 = float(input())
if x1 == x2:
    print("равны")
else:
    print(x1 if x1 > x2 else x2)


value = int(input())
if value % 2:
    print("нечетное")
else:
    print("четное")


digits = input()
ev = ""
od = ""
for ch in digits:
    if ch.isdigit():
        if int(ch) % 2 == 0:
            ev += ch + " "
        else:
            od += ch + " "
print("четные:", ev.strip())
print("нечетные:", od.strip())


num = int(input())
flag = True
if num < 2:
    flag = False
else:
    d = 2
    while d * d <= num:
        if num % d == 0:
            flag = False
            break
        d += 1
print("YES" if flag else "NO")


x = float(input())
y = float(input())
z = float(input())
avg = (x + y + z) / 3
print(avg)


k = int(input())
if k % 7 == 0:
    print("кратно 7")
else:
    print("не кратно 7")


y = int(input())
leap = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)
print("високосный" if leap else "не високосный")


m = int(input())
days = 31
if m == 2:
    days = 28
elif m == 4 or m == 6 or m == 9 or m == 11:
    days = 30
print(days)


a = float(input())
b = float(input())
c = float(input())
half = (a + b + c) / 2
area = (half * (half - a) * (half - b) * (half - c)) ** 0.5
print(area)


n1 = float(input())
n2 = float(input())
n3 = float(input())
print("равны" if n1 == n2 and n2 == n3 else "не равны")


age = int(input())
if age < 18:
    print("несовершеннолетний")
elif age <= 65:
    print("взрослый")
else:
    print("пенсионер")


num = float(input())
if num == 0:
    print("ноль")
elif num > 0:
    print("положительное")
else:
    print("отрицательное")


yr = int(input())
print(29 if (yr % 400 == 0 or (yr % 4 == 0 and yr % 100 != 0)) else 28)


px = float(input())
py = float(input())
inside = 0 <= px <= 5 and 0 <= py <= 5
print("принадлежит" if inside else "не принадлежит")


a = float(input())
b = float(input())
print(a + b)
print(a - b)


n = int(input())
if n % 15 == 0:
    print("кратно 3 и 5")
elif n % 3 == 0:
    print("кратно 3")
elif n % 5 == 0:
    print("кратно 5")
else:
    print("не кратно")


year = int(input())
print("вековой" if year % 100 == 0 else "не вековой")


val = float(input())
print("целое" if val.is_integer() else "дробное")
