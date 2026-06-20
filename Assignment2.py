# Program Name: Assignment2.py
# Course: IT3883/Section W01 (52337)
# Student Name: Jonathan Cruz
# Assignment Number: Assignment 2
# Due Date: 06/19/2026
# Purpose:
# This program reads student grade information from a text file,
# calculates each student's average score, sorts the students
# from highest average to lowest average, and displays the results.
#
# Resources Used:
# Course notes, textbook, instructor materials, and ChatGPT for guidance.

# Create a list to store student names and averages
student_results = []

# Open the input file
with open("students.txt", "r") as input_file:

    # Read each line from the file
    for line in input_file:

        # Split the line into separate pieces
        data = line.strip().split()

        # First item is the student's name
        student_name = data[0]

        # Convert scores to numbers
        scores = []

        for score in data[1:]:
            scores.append(float(score))

        # Calculate average
        average_score = sum(scores) / len(scores)

        # Store name and average
        student_results.append((student_name, average_score))

# Sort by average descending
student_results.sort(key=lambda item: item[1], reverse=True)

# Display results
print("Student Final Averages")
print("----------------------")

for student, average in student_results:
    print(f"{student} {average:.2f}")
