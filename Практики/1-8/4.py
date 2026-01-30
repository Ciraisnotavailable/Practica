x = int(input())
y = int(input())
i = x
while i <= y:
    print(i)
    i += 1


p = int(input())
q = int(input())
step = 1 if p <= q else -1
i = p
while i != q + step:
    print(i)
    i += step


l = int(input())
r = int(input())
for num in range(l, r - 1, -1):
    if num % 2 == 1:
        print(num)


cnt = int(input())
total = 0
i = 0
while i < cnt:
    total += int(input())
    i += 1
print(total)


n = int(input())
res = 0
i = 1
while i <= n:
    res += i * i * i
    i += 1
print(res)


num = int(input())
fact = 1
i = 2
while i <= num:
    fact *= i
    i += 1
print(fact)


n = int(input())
acc = 0
fact = 1
for i in range(1, n + 1):
    fact *= i
    acc += fact
print(acc)


rows = int(input())
for i in range(1, rows + 1):
    print(''.join(str(j) for j in range(1, i + 1)))


n = int(input())
f1 = 0
f2 = 1
total = 0
for _ in range(n):
    total += f1
    f1, f2 = f2, f1 + f2
print(total)


n = int(input())
k = int(input())
idx = 0
f1 = 0
f2 = 1
result = 0
while idx < n + k:
    if idx >= k:
        result += f1
    f1, f2 = f2, f1 + f2
    idx += 1
print(result)
