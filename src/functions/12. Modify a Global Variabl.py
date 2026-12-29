global_var = 10


def change_global_var():
    global global_var  # noqa
    global_var = 20


print('Initial:', global_var)

change_global_var()

print('Modified:', global_var)
