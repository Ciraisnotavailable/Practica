# №1
print("Вариант 1")
n = int(input())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
s = 0
cnt = 0
for i in range(n - 1):
    row = a[i]
    for j in range(i + 1, n):
        v = row[j]
        if v > 0:
            s += v
            cnt += 1
print(s)
print(cnt)


# №2
print("Вариант 2")
n = int(input())
m = []
for _ in range(n):
    m.append(list(map(int, input().split())))

target = sum(m[0])
ok = True

for i in range(n):
    if sum(m[i]) != target:
        ok = False
        break

if ok:
    for j in range(n):
        col_sum = 0
        for i in range(n):
            col_sum += m[i][j]
        if col_sum != target:
            ok = False
            break

if ok:
    d1 = 0
    d2 = 0
    for i in range(n):
        d1 += m[i][i]
        d2 += m[i][n - 1 - i]
    if d1 != target or d2 != target:
        ok = False

print("магический" if ok else "не магический")


# №3
print("Вариант 3")
n = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

sym = True
for i in range(n):
    for j in range(i + 1, n):
        if mat[i][j] != mat[j][i]:
            sym = False
            break
    if not sym:
        break

print("симметричная" if sym else "не симметричная")


# №4
print("Вариант 4")
n = int(input())
m = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

row_sums = []
for i in range(n):
    row_sums.append(sum(mat[i]))

mx_sum = row_sums[0]
mn_sum = row_sums[0]
mx_i = 0
mn_i = 0
for i in range(1, n):
    if row_sums[i] > mx_sum:
        mx_sum = row_sums[i]
        mx_i = i
    if row_sums[i] < mn_sum:
        mn_sum = row_sums[i]
        mn_i = i

print(*mat[mx_i])
print(mx_sum)
print(*mat[mn_i])
print(mn_sum)


# №5
print("Вариант 5")
n = int(input())
m = int(input())
mat = []
for _ in range(n):
    row = list(map(int, input().split()))
    row.sort()
    mat.append(row)
for row in mat:
    print(*row)


# №6
print("Вариант 6")
n = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

for i in range(n):
    mx = mat[i][0]
    for v in mat[i][1:]:
        if v > mx:
            mx = v
    print(mx)

for j in range(n):
    mn = mat[0][j]
    for i in range(1, n):
        if mat[i][j] < mn:
            mn = mat[i][j]
    print(mn)


# №7
print("Вариант 7")
n = int(input())
mat = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(i, n):
        v = int(input())
        mat[i][j] = v
        mat[j][i] = v
for row in mat:
    print(*row)


# №8
print("Вариант 8")
n = int(input())
k = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(float, input().split())))

d = mat[k][k]
for j in range(n):
    mat[k][j] = mat[k][j] / d

for row in mat:
    print(*row)


# №9
print("Вариант 9")
n = int(input())
k = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

count = 0
best = None
for i in range(n):
    for j in range(n):
        v = mat[i][j]
        if v % k == 0:
            count += 1
            if best is None or v > best:
                best = v
print(count)
if best is not None:
    print(best)


# №10
print("Вариант 10")
n = int(input())
m = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

found = False
ans = None
for i in range(n):
    row = mat[i]
    inc = True
    dec = True
    for j in range(m - 1):
        if row[j] > row[j + 1]:
            inc = False
        if row[j] < row[j + 1]:
            dec = False
    if inc or dec:
        mx = row[0]
        for v in row[1:]:
            if v > mx:
                mx = v
        if (not found) or mx > ans:
            ans = mx
            found = True

print(ans if found else "нет")


# №11
print("Вариант 11")
n = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

mn = mat[0][0]
for i in range(n):
    for j in range(n):
        if mat[i][j] < mn:
            mn = mat[i][j]

for i in range(n):
    has = False
    for v in mat[i]:
        if v == mn:
            has = True
            break
    if has:
        print(sum(mat[i]))
        break


# №12
print("Вариант 12")
n = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

idxs = []
for k in range(n):
    same = True
    for i in range(n):
        if mat[k][i] != mat[i][k]:
            same = False
            break
    if same:
        idxs.append(k)
print(*idxs)


# №13
print("Вариант 13")
n = int(input())
m = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

for i in range(0, n, 2):
    mn = mat[i][0]
    for v in mat[i][1:]:
        if v < mn:
            mn = v
    print(mn)


# №14
print("Вариант 14")
n = int(input())
m_idx = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

max_i = 0
max_val = mat[0][0]
for i in range(1, n):
    if mat[i][i] > max_val:
        max_val = mat[i][i]
        max_i = i

mat[max_i], mat[m_idx] = mat[m_idx], mat[max_i]
for row in mat:
    print(*row)


# №15
print("Вариант 15")
n = int(input())
m = int(input())
c = int(input())
d = int(input())
mat = []
for _ in range(n):
    mat.append(list(map(int, input().split())))

rows = []
for i in range(n):
    found = False
    for v in mat[i]:
        if v == c:
            found = True
            break
    if found:
        rows.append(i)
        for j in range(m):
            mat[i][j] *= d

print(*rows)
for row in mat:
    print(*row)
