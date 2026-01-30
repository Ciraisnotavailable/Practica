import math

# Вариант 0
print("Вариант 0")
def tri_area(a, b, c):
    p = (a + b + c) / 2
    v = p * (p - a) * (p - b) * (p - c)
    return math.sqrt(v) if v >= 0 else 0.0

t1 = (float(input()), float(input()), float(input()))
t2 = (float(input()), float(input()), float(input()))
t3 = (float(input()), float(input()), float(input()))
s1 = tri_area(*t1)
s2 = tri_area(*t2)
s3 = tri_area(*t3)
if s1 == s2 and s2 == s3:
    print("равновеликие")
else:
    print("не равновеликие")


# Вариант 1
print("Вариант 1")
mode = int(input())
if mode == 1:
    r = float(input())
    print(math.pi * r ** 2)
elif mode == 2:
    a = float(input())
    b = float(input())
    print(a * b)
else:
    base = float(input())
    h = float(input())
    print(base * h / 2)


# Вариант 2
print("Вариант 2")
a = float(input())
one = (math.sqrt(3) * a * a) / 4
print(one * 6)


# Вариант 3
print("Вариант 3")
a1 = float(input()); b1 = float(input())
a2 = float(input()); b2 = float(input())
h1 = math.hypot(a1, b1)
h2 = math.hypot(a2, b2)
if h1 > h2:
    print("первая больше")
elif h2 > h1:
    print("вторая больше")
else:
    print("равны")


# Вариант 4
print("Вариант 4")
def gcd2(x, y):
    x, y = abs(x), abs(y)
    while y != 0:
        x, y = y, x % y
    return x

A = int(input()); B = int(input()); C = int(input()); D = int(input())
num = A * D
den = B * C
g = gcd2(num, den)
print(f"{num // g}/{den // g}")


# Вариант 5
print("Вариант 5")
def gcd2(x, y):
    x, y = abs(x), abs(y)
    while y != 0:
        x, y = y, x % y
    return x

A = int(input()); B = int(input()); C = int(input()); D = int(input())
num = A * D - C * B
den = B * D
g = gcd2(num, den)
print(f"{num // g}/{den // g}")


# Вариант 6
print("Вариант 6")
def gcd2(x, y):
    x, y = abs(x), abs(y)
    while y:
        x, y = y, x % y
    return x

def lcm2(x, y):
    return abs(x * y) // gcd2(x, y) if x != 0 and y != 0 else 0

u = int(input())
v = int(input())
print(gcd2(u, v))
print(lcm2(u, v))


# Вариант 7
print("Вариант 7")
x = float(input()); y = float(input()); z = float(input()); t = float(input())
d = math.hypot(x, y)

p1 = (x + y + d) / 2
p2 = (z + t + d) / 2

sA = math.sqrt(max(0.0, p1 * (p1 - x) * (p1 - y) * (p1 - d)))
sB = math.sqrt(max(0.0, p2 * (p2 - z) * (p2 - t) * (p2 - d)))
print(sA + sB)


# Вариант 8
print("Вариант 8")
n = int(input())
def all_digits_divide(num):
    tmp = num
    while tmp > 0:
        d = tmp % 10
        if d == 0 or num % d != 0:
            return False
        tmp //= 10
    return True

for val in range(1, n + 1):
    if all_digits_divide(val):
        print(val)


# Вариант 9
print("Вариант 9")
n = int(input())
steps = 0
while n > 0:
    s = 0
    t = n
    while t > 0:
        s += t % 10
        t //= 10
    n -= s
    steps += 1
print(steps)


# Вариант 10
print("Вариант 10")
N = int(input())
a = int(input()); b = int(input()); c = int(input())
allowed = {str(a), str(b), str(c)}
count = 0
for num in range(100, N + 1):
    ok = True
    for ch in str(num):
        if ch not in allowed:
            ok = False
            break
    if ok:
        count += 1
print(count)


# Вариант 11
print("Вариант 11")
n = int(input())

def prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True

for k in range(n, 2 * n - 1):
    if prime(k) and prime(k + 2):
        print(k, k + 2)


# Вариант 12
print("Вариант 12")
N = int(input())

def sum_proper_divs(x):
    if x == 1:
        return 0
    s = 1
    d = 2
    while d * d <= x:
        if x % d == 0:
            s += d
            q = x // d
            if q != d:
                s += q
        d += 1
    return s

for a in range(1, N + 1):
    b = sum_proper_divs(a)
    if b > a and b <= N and sum_proper_divs(b) == a:
        print(a, b)


# Вариант 13
print("Вариант 13")
k = int(input())

for num in range(1, k + 1):
    s = str(num)
    p = len(s)
    total = 0
    for ch in s:
        total += int(ch) ** p
    if total == num:
        print(num)


# Вариант 14
print("Вариант 14")
M = int(input())
N = int(input())

def divisors_count(x):
    cnt = 0
    d = 1
    while d * d <= x:
        if x % d == 0:
            cnt += 1
            if d != x // d:
                cnt += 1
        d += 1
    return cnt

best = -1
ans = []
for num in range(M, N + 1):
    c = divisors_count(num)
    if c > best:
        best = c
        ans = [num]
    elif c == best:
        ans.append(num)
print(*ans)


# Вариант 15
print("Вариант 15")
n = int(input())

def prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True

def is_bin_pal(x):
    bits = format(x, 'b')
    return bits == bits[::-1]

for i in range(2, n + 1):
    if prime(i) and is_bin_pal(i):
        print(i)
