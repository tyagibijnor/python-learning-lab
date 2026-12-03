## Task 1
student = {"Navneet": 80, "Rohit": 90, "Amit": 70, "Sahil": 60}

input_name = input("Enter the student's name : ")
if input_name in student:
    print(f"{input_name}'s marks: {student[input_name]} ")
else:
    print(f"Student not found.")

# if the student exists in the dictionary.
"""
Expected Output:
Enter the student's name : Navneet
Navneet's marks: 80
"""

# If the student does not exist in the dictionary:
"""
Expected Output:    
Enter the student's name : tyagi
Student not found.
"""
