def length_of_last_word(s):
    s = s.strip()
    words = s.split()
    return len(words[-1])

print(length_of_last_word("Hello World"))
print(length_of_last_word(" Envole-moi vers la lune "))
print(length_of_last_word("Luffy est toujours Joyboy"))
