from termcolor import colored


class Car:
    def __init__(self, make: str, model: str, year: int):
        self.make = make.title()
        self.model = model.title()
        self.year = year

    def start_engine(self):
        print(
            f'The {self.year} {self.make} {self.model} engine is \
{colored("running!", (255, 165, 0))}'
        )


car_1 = Car('toyota', 'Camry', 2022)
car_1.start_engine()
