class Student:
    """
    A class to securely manage a student's name and grades.
    Grades are stored in a dictionary mapping subject names to scores.
    """

    # --- FIX: Changed _init_ to __init__ ---
    def __init__(self, name):
        """
        Initializes a new Student object.
        :param name: The name of the student (string).
        """
        # Private attribute for the student's name
        self.__name = name
        # Private attribute to store grades: {subject: score}
        self.__grades = {}

    def add_grade(self, subject, score):
        """
        Adds or updates a score for a given subject.
        Only allows scores between 0 and 100, inclusive.

        :param subject: The name of the subject (string).
        :param score: The numerical score (int or float).
        :return: True if the grade was added/updated, False otherwise.
        """
        # Requirement: Only allow scores between 0 and 100
        if 0 <= score <= 100:
            self.__grades[subject] = score
            print(f"✅ Grade for {subject} added/updated to {score}.")
            return True
        else:
            print(f"❌ Error: Score {score} for {subject} is invalid. Scores must be between 0 and 100.")
            return False

    def calculate_average(self):
        """
        Computes the Grade Point Average (GPA) based on the current grades.
        :return: The average score (float), or 0.0 if there are no grades.
        """
        # If there are no grades, the average is 0
        if not self.__grades:
            return 0.0

        total_score = sum(self.__grades.values())
        number_of_subjects = len(self.__grades)

        # GPA is the sum of scores divided by the number of subjects
        gpa = total_score / number_of_subjects
        return gpa

    def get_info(self):
        """
        Shows the student's name and calculated average (GPA).
        """
        average = self.calculate_average()
        print("\n" + "="*30)
        print(f"Student Name: {self.__name}")
        print(f"Calculated GPA: {average:.2f}") # Formats the average to two decimal places
        print("="*30)
        # Optional: Print all grades for a complete view
        # print("Grades:", self.__grades)


# --- Example Usage ---

# 1. Create a Student object
student1 = Student("Alex Johnson") # This line now correctly calls __init__

# 2. Add grades (one valid, one invalid, one to update)
print("--- Adding Grades ---")
student1.add_grade("Math", 85)
student1.add_grade("Science", 92.5)
student1.add_grade("History", 105) # This should fail due to validation
student1.add_grade("Math", 88) # Update the existing Math grade

# 3. Calculate and display information
print("\n--- Student Info ---")
student1.get_info()

# 4. Example for a student with no grades
student2 = Student("Maria Lee")
print("\n--- Student Info (No Grades) ---")
student2.get_info()