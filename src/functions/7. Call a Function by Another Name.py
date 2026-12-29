def display_student(name: str, age: int) -> str:
    return f'{name.capitalize()} {age}'


show_student = display_student

pedro = show_student('pedro', 26)

print(pedro)
