from itertools import permutations


ans = 0
for val in set(permutations('ВОРОТА',)):
    val = ''.join(val)
    for i in 'ОА':
        val = val.replace(i,'*')
    if '**' not in val:
        ans += 1
print(ans)