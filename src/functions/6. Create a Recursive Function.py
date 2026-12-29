def addition(sum_range: int):
    if sum_range:
        return sum_range + addition(sum_range - 1)

    else:
        return 0


result = addition(10)
print(result)
