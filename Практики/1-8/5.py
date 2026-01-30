s = input()
parts = s.split()
ans = 0
for w in parts:
    if w and w[0].casefold() == 'е':
        ans += 1
print(ans)

s = input()
c = 0
out = []
for ch in s:
    if ch == ':':
        c += 1
        out.append('%')
    else:
        out.append(ch)
print(''.join(out))
print(c)

s = input()
dots = 0
buf = []
for ch in s:
    if ch == '.':
        dots += 1
    else:
        buf.append(ch)
print(''.join(buf))
print(dots)

s = input()
cnt = 0
buf = []
for ch in s:
    if ch == 'а':
        cnt += 1
        buf.append('о')
    elif ch == 'А':
        cnt += 1
        buf.append('О')
    else:
        buf.append(ch)
print(''.join(buf))
print(cnt)
print(len(s))

print(input().casefold())

s = input()
cnt = 0
buf = []
for ch in s:
    if ch == 'а' or ch == 'А':
        cnt += 1
    else:
        buf.append(ch)
print(''.join(buf))
print(cnt)

s = input()
cnt = 0
buf = []
for ch in s:
    if ch == 'а' or ch == 'А':
        cnt += 1
    else:
        buf.append(ch)
print(''.join(buf))
print(cnt)

s = input()
mid = len(s) // 2
left = []
for i, ch in enumerate(s):
    if i < mid and ch.casefold() == 'п':
        left.append('*')
    else:
        left.append(ch)
print(''.join(left))

s = input().rstrip('.')
parts = [w for w in s.split() if w]
print(len(parts))


text = input().casefold().split()
w = input().casefold()
k = 0
for token in text:
    if token == w:
        k += 1
print(k)

s = input()
parts = s.split()
res = []
for w in parts:
    res.append(w[:1].upper() + w[1:].lower() if w else w)
print(' '.join(res))

s = input()
best = 0
cur = 0
for ch in s:
    if ch == 'н':
        cur += 1
        if cur > best:
            best = cur
    else:
        cur = 0

out = []
for ch in s:
    out.append('.' if ch == '!' else ch)

print(best)
print(''.join(out))

s = input()
for w in s.split():
    if w.endswith('я'):
        print(w)

s = input()
l = s.find('(')
r = s.find(')', l + 1)
if l != -1 and r != -1:
    print(s[l + 1:r])

s = input()
words = s.split()

for w in words:
    if w and w[0].casefold() == 'а':
        print(w)

for w in words:
    if w and w[-1].casefold() == 'я':
        print(w)

s = input().casefold()
cnt = 0
for ch in s:
    if ch == 'т':
        cnt += 1
print(cnt)


