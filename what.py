#Hello admin and Thank You for others
users = ["jane", "marlyn" , "pheonix", "sudha" , "admin"]

if users:
    for user in users:
        if user == "admin":
            print("Hello admin, would you like to see a status report?")
        else:
             print(f"Hello {user}, thank you for logging again")
print("task completed")
