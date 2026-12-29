def add_five_to_sum(number_1: float, number_2: float) -> float:

    def hidden_sum(number_1: float, number_2: float) -> float:
        return number_1 + number_2

    return hidden_sum(number_1, number_2) + 5


result = add_five_to_sum(5, 10)
print(result)
