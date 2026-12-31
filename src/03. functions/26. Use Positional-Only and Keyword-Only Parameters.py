def create_user(username, /, *, admin: bool = False, active: bool = True):
    return f'{username} (admin={admin}, active={active})'


print(create_user('emma'))
print(create_user('kelly', admin=True))

try:
    create_user(username='ben')
except TypeError as e:
    print('TypeError:', e)

try:
    create_user('ben', True)
except TypeError as e:
    print('TypeError:', e)
