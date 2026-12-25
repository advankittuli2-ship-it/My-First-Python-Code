#checking usernames avaliability
current_users = ["ram", "shyam" , "ghanshyam" , "ayaram" , "gayaram"]

new_users = ["ram" , "ravan" , "vibhishan" , "sita" , "laxman"]

for user in new_users:
    if user in current_users:
        print("Sorry, choose another User Name, this one is already taken")
    else:
        print("User Name avaliable")

print("User Names Avaliability completed")
