def create_student(student_id, name):
    """
    Creates and returns a student dictionary.
    """
    return {
        "id": student_id,
        "name": name,
        "attendance": {}
    }

student = create_student(1, "Alice")
print(student)
