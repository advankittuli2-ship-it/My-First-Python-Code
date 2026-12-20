life_stage = int(input( ))
if life_stage <= 2:
    print("The person is a baby")
elif life_stage <= 4:
    print("The person is a toddler")
elif life_stage <= 13:
    print("The person is a kid")
elif life_stage <= 20:
    print("The person is a teenager")
elif life_stage <= 65:
    print("The person is an adult")
else:
    print("The person is an elder")
