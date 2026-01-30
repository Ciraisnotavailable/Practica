# №0
n = int(input())
limit = int(input())
data = []
for _ in range(n):
    data.append(int(input()))
filtered = []
for v in data:
    if abs(v) > limit:
        filtered.append(v)
print(limit)
print(data)
print(filtered)


# №1
size = int(input())
nums = []
for _ in range(size):
    nums.append(int(input()))
mx = nums[0]
for v in nums[1:]:
    if v > mx:
        mx = v
print(mx)


# №2
size = int(input())
nums = []
for _ in range(size):
    nums.append(int(input()))
mn = nums[0]
pos = 0
for i in range(1, size):
    if nums[i] < mn:
        mn = nums[i]
        pos = i
print(mn)
print(pos)


# №3
n = int(input())
arr = []
for _ in range(n):
    arr.append(int(input()))
total = 0
i = 1
while i < n:
    total += arr[i]
    i += 2
print(arr)
print(total)


# №4
arr = []
for _ in range(8):
    arr.append(int(input()))
mx = arr[0]
idx = 0
for i in range(1, 8):
    if arr[i] > mx:
        mx = arr[i]
        idx = i
print(mx)
print(idx)


# №5
nums = []
for _ in range(10):
    nums.append(int(input()))
for i in range(len(nums) - 1):
    if nums[i] < 0 and nums[i + 1] < 0:
        print(nums[i], nums[i + 1])


# №6
nums = []
for _ in range(10):
    nums.append(int(input()))
mx = max(nums)
less = 0
more = 0
for v in nums:
    if v < mx:
        less += 1
    elif v > mx:
        more += 1
print(less)
print(more)


# №7
n = int(input())
nums = []
for _ in range(n):
    nums.append(int(input()))
s = 0
p = 1
for i in range(n):
    if i % 2 == 0:
        s += nums[i]
    else:
        p *= nums[i]
print(s)
print(p)


# №8
nums = []
for _ in range(8):
    nums.append(int(input()))
s = 0
p = 1
for v in nums:
    s += v
    p *= v
print(s)
print(p)


# №9
nums = []
for _ in range(10):
    nums.append(int(input()))
min_abs = abs(nums[0])
for v in nums[1:]:
    if abs(v) < min_abs:
        min_abs = abs(v)
print(min_abs)
print(nums[::-1])


# №10
nums = []
for _ in range(8):
    nums.append(int(input()))
duplicates = []
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == nums[j] and nums[i] not in duplicates:
            duplicates.append(nums[i])
if duplicates:
    print(duplicates)
else:
    print("нет")


# №11
nums = []
for _ in range(10):
    nums.append(int(input()))
evens = []
for v in nums:
    if v % 2 == 0:
        evens.append(v)
if evens:
    print(max(evens))
else:
    print("нет")


# №12
nums = []
for _ in range(10):
    nums.append(int(input()))
odds = []
for v in nums:
    if v % 2 != 0:
        odds.append(v)
if odds:
    print(min(odds))
else:
    print("нет")


# №13
nums = []
for _ in range(8):
    nums.append(int(input()))
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == nums[j]:
            print(nums[i], [i, j])


# №14
nums = []
for _ in range(10):
    nums.append(int(input()))
i_min = nums.index(min(nums))
i_max = nums.index(max(nums))
nums[i_min], nums[i_max] = nums[i_max], nums[i_min]
print(nums)


# №15
nums = []
for _ in range(10):
    nums.append(int(input()))
res = []
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == nums[j] and nums[i] not in res:
            res.append(nums[i])
print(res)
