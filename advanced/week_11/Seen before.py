# For each number, print YES if it has appeared earlier, otherwise NO

digits = input().split()
new_digits = [int(i) for i in digits]

seen = set()
for i in new_digits:
    if i in seen:
        print('YES')
    else:
        print('NO')
        seen.add(i)