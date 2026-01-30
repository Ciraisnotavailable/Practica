import math

x = int(input("Введите x: "))
t = int(input("Введите t: "))

z = ((9 * math.pi * t + 10 * math.cos(x)) / (math.sqrt(t) - math.fabs(math.sin(t)))) * math.pow(math.e, x)

print("{0:.2f}".format(z))
