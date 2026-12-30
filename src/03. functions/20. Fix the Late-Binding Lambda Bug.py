buggy = [lambda x: x * i for i in range(1, 4)]

print('Buggy:', [f(10) for f in buggy])

fixed = [lambda x, i=i: x * i for i in range(1, 4)]

print('Fixed:', [f(10) for f in fixed])
