def remove_chars(
    n: int,
    word: str = 'pynative',
):
    """
    This function removes the first n characters from the given string.
    It returns the modified string.
    """
    print(f'Original word: {word}')
    sliced_string = word[n:]
    return sliced_string


print('Removing characters from a string...\n')
print(remove_chars(4))
print()
print(remove_chars(2))
