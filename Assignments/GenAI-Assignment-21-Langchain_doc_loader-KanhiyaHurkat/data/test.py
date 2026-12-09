# Student Marks Calculator

print("Welcome to Student Marks Calculator!")

# Get student details
name = input("Enter student name: ")

# Get marks
maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

# Calculate total and percentage
total = maths + science + english
percentage = total / 3

# Display results
print("\n----- Student Result -----")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

# Check grade
if percentage >= 90:
    print("Grade: A")
elif percentage >= 75:
    print("Grade: B")
elif percentage >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")