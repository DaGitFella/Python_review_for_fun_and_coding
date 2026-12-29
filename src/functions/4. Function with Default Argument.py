from termcolor import colored


def show_employee(name: str, salary: float = 9000) -> str:
    return f'{colored("name", "red")}: {name.capitalize()}{" ":4} \
    {colored("salary", "blue")}: {salary}'


employee_1 = show_employee('ben', 12000)
employee_2 = show_employee('jessa')

print(employee_1)
print(employee_2)
