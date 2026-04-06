import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
#option 1
rand_index = random.randint(0, len(friends) - 1)
print(friends[rand_index])

#option 2
print(random.choice(friends))