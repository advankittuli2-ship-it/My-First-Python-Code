students_in_school = ["ram" , "shyam", "mohit" , "raghav" , "saurav" , "sachin"]

if students_in_school:
    for student in students_in_school:
        if student == "ram":
            print("Sorry, Ram is not present today")
        else:
            print(f"{student} has reached school")
    print("\nAttendence completed")
else: 
    print("No student has rached school today")

            