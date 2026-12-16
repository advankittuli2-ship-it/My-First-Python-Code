ages = [45, 23, 1, 9, 5, 67, 78, 21]
for num in ages:
    if num <= 5:
        ticket_price = 0
    elif num <= 18:
        ticket_price = 40
    elif num <= 65:
        ticket_price = 100
    else:
        ticket_price = 20

    print(f"You admission fees is {ticket_price}")
        