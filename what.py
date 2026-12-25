#checking usernames avaliability - not case sensitive 
current_users = ["RAM", "shyam" , "ghanshyam" , "ayaram" , "gayaram"]
new_users = ["ram" , "ravan" , "vibhishan" , "sita" , "laxman"]
current_users_lower = [user.lower() for user in current_users]
print(current_users)
print(current_users_lower)

for user in new_users:
    if user.lower() in current_users_lower:
        print("Sorry, choose another User Name, this one is already taken")
    else:
        print("User Name avaliable")

print("\nUser Names Avaliability completed")
