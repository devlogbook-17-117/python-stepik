# Count unique students with a correct solution and the percentage of correct attempts

from math import floor

n = int(input())
mult = [input() for _ in range(n)]
# set() removes duplicates, so each student is counted once
collect = ['-' for i in set(mult) if i[i.index(':') + 2:] == 'Correct']

count = sum(i.endswith('Correct') for i in mult)
if count != 0:
    percent = floor(100 * count / n + 0.5)
    print(f'''Верно решили {len(collect)} учащихся
Из всех попыток {percent}% верных''')
else:
    print('Вы можете стать первым, кто решит эту задачу')