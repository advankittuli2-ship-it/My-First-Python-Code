ages = [45, 23, 1, 9, 5, 67, 78, 21]
for num in ages:
    if num <= 5:
        ticket_price = 0
    elif num <= 20:
        ticket_price = 50
    else:
        ticket_price = 200

    print(f"Your admission Ticket Price is {ticket_price}.")
        