# TODO-1: Ask the user for input
true = True
bid_data = {}
while true:
    name = input("What is your name?: ")
    bid = input("What's your bid?: $")
    any_other = input("Ae there any other bidders? Type 'Yes' or 'No'.")
    # TODO-2: Save data into dictionary {name: price}
    bid_data[name] = int(bid)
    # TODO-3: Whether if new bids need to be added
    if any_other == 'Yes':
        print("\n" * 20)
# TODO-4: Compare bids in dictionary
    elif any_other == 'No':
        true = False
max = 0
person = ""
for key in bid_data:
    if bid_data[key] > max:
        max = bid_data[key]
        person = key
print(f"The winner is {person} with a bid of ${str(max)}")

