from termcolor import colored

try:
    interval = int(input('Type your desired interval (1-n): '))
except ValueError:
    print('Invalid input type for number.')
    raise SystemExit(1)

print(colored('\nStating cube calculation in interval...', 'blue'))
for number in range(1, interval + 1):
    cube = pow(number, 3)
    print(
        f'Current number is : {colored(number, "green")} and the cube is \
{colored(cube, (255, 165, 0))}'
    )
