age = int(input('Enter your age '))
if age <= 5:
    ticket_price = 0
elif age <= 18:
    ticket_price = 40
elif age <= 65:
    ticket_price = 100

elif age > 65:
    ticket_price = 20

print(f"You admission fees is {ticket_price} ")
        