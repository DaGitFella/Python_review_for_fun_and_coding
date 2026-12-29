def print_info(**kwargs):

    for key, value in kwargs.items():
        print(f'{key}: {value}')


print_info(name='Baesse', age=14, city='San Francisco')
