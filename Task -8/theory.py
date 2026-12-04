from itertools import *
# Формирует все возможные комбинации с повторениями
for val in product('ФОКУС', repeat=5):
    val = ''.join(val)

for pos, val in enumerate(product('ФОКУС', repeat=5)):
    val = ''.join(val)
# Буквы в алфавитном порядке
alph = sorted('ddd')

# Буквы в обратном алфавитном порядке
alph = sorted

#Варианты проверки, что символы в строке уникальные

eval(' and '.join(map(str, [val.count(i) == 1 for i in 'ПОБЕДА']))) or \
                sum(val.count(i) == 1 for i in 'ПОБЕДА') == 6 or \
                all(val.count(i) == 1 for i in 'ПОБЕДА') or \
                len(set(val)) == len(val)

# Формирует все возможные перестановки
for val in set(permutations('123',r=2)):
    val = ''.join(val)