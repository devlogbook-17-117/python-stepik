# Count students who study only one of the two subjects

myset = [input() for _ in range(int(input()) + int(input()))]
difference = len(myset) - len(set(myset))  # students who study both
only_one = len(myset) - difference * 2

if only_one != 0:
    print(only_one)
else:
    print('NO')