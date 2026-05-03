# Python Intro Exercise
def exercise_1_basics():
    """
    Goal: Practice basic syntax and string formatting.
    Task: Create variables for a course name and a number of students.
    Print a sentence using an f-string.
    """

    course = "Programming Methods III"
    students = 25
    print(f"The course {course} has {students} students.")

def exercise_2_collections():
    """
    Goal: Manipulate lists and dictionaries.
    Task:
    1. Create a list of 5 colors.
    2. Add a 6th color to the end.
    3. Create a dictionary with keys 'name' and 'gpa'
    """
    colors = ["Red", "Blue", "Green", "Yellow", "Purple"]
    colors.append("Orange")

    student_info = {
        "name": "Alex",
        "gpa": 3.8
    }

    print(f"Colors: {colors}")
    print(f"Student: {student_info}")

def exercise_3_logic():
    """
    Goal: Use loops and conditionals.
    Task: Iterate through a list of numbers.
    If a number is even, add it to a new list called 'evens'.
    """
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    evens = []

    for num in numbers:
        if num % 2 == 0:
            evens.append(num)
    print(f"Evens: {evens}")

if __name__ == "__main__":
    print("--- Exercise 1 ---")
    exercise_1_basics()
    print("--- Exercise 2 ---")
    exercise_2_collections()
    print("--- Exercise 3 ---")
    exercise_3_logic()