visitors_ages = [23, 45, 9, 75 , 4, 34, 89, 12, 8]
for num in visitors_ages:
    if num <= 10:
        print("Kid, Your entry is free")
    elif num <= 40:
        print("Dear Adult, your entry is Rs.1000/-")
    else:
        print("Old person, your entry is Rs.5000/-")
