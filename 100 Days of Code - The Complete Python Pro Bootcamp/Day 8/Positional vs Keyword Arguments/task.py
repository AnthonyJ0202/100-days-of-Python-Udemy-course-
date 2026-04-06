#  # Functions with input
#
# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")
#
#
# greet_with_name("Jack Bauer")
# def greet_with(name, location):
#     print(f"Hello {name}")
#     print(f"What is it like in {location}?")
#
# greet_with(location="Tokyo", name="Seoin")
def calculate_love_score(name1, name2):
    combined = (name1 + name2).lower()
    TRUE_LOVE = "truelove"
    total = 0
    for i in TRUE_LOVE:
        for char in combined:
            if i == char:
                total += 1
    print(total)

    calculate_love_score("Kanye West", "Kim Kardashian")