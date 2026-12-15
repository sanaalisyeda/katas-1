def alternate_case(word):
    alternated = ""
    count = 0

    for character in word:
        if character.isalpha():
            if count % 2 == 0:
                alternated += character.upper()
                count += 1
            else:
                alternated += character.lower()
                count += 1
        else:
            alternated += character

    return alternated
print(alternate_case("Hello world"))
        