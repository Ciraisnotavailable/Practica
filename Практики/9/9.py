with open('vvod.txt') as fin:
    first = fin.readline().split()
    rows = int(first[0])
    cols = int(first[1])
    data = []
    for _ in range(rows):
        data.append(list(map(int, fin.readline().split())))

row_sums = []
for r in data:
    total = 0
    for x in r:
        total += x
    row_sums.append(total)

max_index = 0
min_index = 0
for i in range(1, rows):
    if row_sums[i] > row_sums[max_index]:
        max_index = i
    if row_sums[i] < row_sums[min_index]:
        min_index = i

with open('vivod.txt', 'w') as fout:
    for r in data:
        fout.write(' '.join(str(x) for x in r) + '\n')

    fout.write('Строка с наибольшей суммой: ' +
               ' '.join(str(x) for x in data[max_index]) + '\n')
    fout.write('Ее сумма: ' + str(row_sums[max_index]) + '\n')

    fout.write('Строка с наименьшей суммой: ' +
               ' '.join(str(x) for x in data[min_index]) + '\n')
    fout.write('Ее сумма: ' + str(row_sums[min_index]))
