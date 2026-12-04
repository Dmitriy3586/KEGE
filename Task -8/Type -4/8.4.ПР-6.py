from itertools import permutations


ans = 0
for val in set(permutations('РОСОМАХА',r= 8)):
    val = ''.join(val)
    for i in 'ОА':
        val = val.replace(i,'*')
    if '**' not in val:
        for i in 'РСМХ':
            val = val.replace(i,'!')
        if '!!' not in val:
            ans +=1
print(ans)