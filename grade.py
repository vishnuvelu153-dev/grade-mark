def get_grade(marks):
    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100")
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "E"


if __name__ == "__main__":
    try:
        marks = float(input("Enter marks (0-100): "))
        print(f"Grade: {get_grade(marks)}")
    except ValueError as e:
                print(f"Invalid input: {e}")