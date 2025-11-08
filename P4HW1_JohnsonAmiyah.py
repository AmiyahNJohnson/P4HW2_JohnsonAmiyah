# Amiyah Johnson
# November 5, 2025
# P4HW1
# This program asks the user for multiple test scores, validates each score,
# removes the lowest one, then calculates and displays the average and letter grade.

# Pseudocode:
# 1. Ask the user how many scores they want to enter
# 2. Create an empty list to store the scores
# 3. Use a loop to collect each score
# a. Validate that the score is between 0 and 100
# b. If invalid, display error message and ask again
# 4. After all valid scores are entered:
# a. Display the lowest score
# b. Remove it from the list
# c. Display the modified list
# d. Calculate the average of remaining scores
# e. Display the average
# f. Determine the letter grade (A–F)
# g. Display the letter grade

# Step 1: Ask for number of scores
num_scores = int(input("How many scores do you want to enter? "))

# Step 2: Initialize an empty list
scores = []

# Step 3: Loop to collect scores
for i in range(num_scores):
score = float(input(f"Enter score #{i+1}: "))

# Validation loop
while score < 0 or score > 100:
print("\nINVALID Score entered!!!!")
print("Score should be between 0 and 100")
score = float(input(f"Enter score #{i+1} again: "))

scores.append(score)

# Step 4: Process and display results
print("\n--------------Results--------------")
lowest = min(scores)
print(f"Lowest Score : {lowest:.1f}")

# Remove lowest score
scores.remove(lowest)

print(f"Modified List : {scores}")

# Calculate average
average = sum(scores) / len(scores)
print(f"Scores Average : {average:.2f}")

# Determine letter grade
if average >= 90:
grade = "A"
elif average >= 80:
grade = "B"
elif average >= 70:
grade = "C"
elif average >= 60:
grade = "D"
else:
grade = "F"

print(f"Grade : {grade}")
print("-----------------------------------")
