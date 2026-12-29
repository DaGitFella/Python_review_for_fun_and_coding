def describe_pet(animal_type: str, pet_name: str) -> str:
    phrase_1 = f'I have a {animal_type}'
    phrase_2 = f"My {animal_type}'s name is {pet_name.capitalize()}"

    return f'{phrase_1}\n{phrase_2}'


description_1 = describe_pet('hamster', 'harry')
description_2 = describe_pet(pet_name='potter', animal_type='dog')

print(description_1)
print()
print(description_2)
