#using multiple lists
avalaible_burgers = ["chicken burger", "mutton burger" ,"fish burger"] 

requested_burgers = ["chicken burger" , "mutton burger", "veg burger"]

for requested_burger in requested_burgers:
    if requested_burger in avalaible_burgers:
        print(f"{requested_burger} is given to customer")
    else:
        print(f"Sorry, {requested_burger} is not avalible tooday but we have other exciting options")
print("\n finished delivering burgers to the customer")
