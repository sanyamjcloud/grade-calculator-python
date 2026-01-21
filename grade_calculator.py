# Grade Calculator Program

marks = int(input("Enter your marks (0-100): "))

# Invalid marks check
if marks < 0 or marks > 100:
    print("Invalid marks! Please enter marks between 0 and 100.")

# Grade calculation
elif marks >= 90 and marks <= 100:
    grade = "A+"
elif marks >= 80 and marks < 90:
    grade = "A"
elif marks >= 70 and marks < 80:
    grade = "B"
elif marks >= 60 and marks < 70:
    grade = "C"
elif marks >= 50 and marks < 60:
    grade = "D"
else:
    grade = "F"

# Business rules using nested conditions
if marks >= 0 and marks <= 100:
    if grade == "F":
        print("You have failed. Better luck next time.")
    else:
        print("You passed!")

        if grade == "A+":
            print("Excellent performance! Distinction.")
        elif grade == "A":
            print("Very good performance.")
        else:
            print("Good effort. Keep improving.")

    print("Your Grade is:", grade)
