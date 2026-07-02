# This file contains util functions that I use in the app

def standardize_grade(grade):
    """
    Returns the corresponding GPA based on the original grade

    Parameters:
        grade (int): the numerical (%) grade of the student

    Returns:
        float: The corresponding standardized GPA grade
    """
    if grade >= 96:
        return 4.0
    elif grade >= 90:
        return 3.67
    elif grade >= 86:
        return 3.33
    elif grade >= 83:
        return 3
    elif grade >= 80:
        return 2.67
    elif grade >= 76:
        return 2.33
    elif grade >= 73:
        return 2
    elif grade >= 70:
        return 1.67
    elif grade >= 65:
        return 1.33
    elif grade >= 60:
        return 1
    else:
        return 0