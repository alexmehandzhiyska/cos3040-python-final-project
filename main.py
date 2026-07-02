import re
import csv
import json
from typing import Optional, Callable

from entities import Student, GraduateStudent
from constants import THESIS_TITLE_KEY, RESEARCH_AREA_KEY

# This is the main file of the app. It walks the user through the process of listing, searching, filtering, sorting, and adding students.

def load_students_from_csv(file_name: str) -> Optional[list[Student]]:
    """
    Loads student records from a CSV file and creates Student or GraduateStudent objects.

    Parameters:
        file_name (str): The path to the CSV file to load

    Returns:
        Optional[list[Student]]: List of Student objects if successful, None if error occurs
    """
    students: list[Student] = []

    if not file_name.lower().endswith('.csv'):
        file_name += '.csv'

    try:
        with open(file_name) as csv_file:
            reader = csv.DictReader(csv_file)

            for row in reader:
                name = row['name']
                _id = int(row['id'])
                email = row['email']
                major = row['major']
                _type = row['type']

                grades_dict = {}

                if 'grades' in row and row['grades']:
                    grades_str = row['grades'].strip()

                    if grades_str:
                        grade_pairs = grades_str.split(';')

                        for pair in grade_pairs:
                            if ':' in pair:
                                try:
                                    course, grade_str = pair.split(':')
                                    course = course.strip()
                                    grade = int(grade_str.strip())
                                    grades_dict[course] = grade
                                except ValueError as e:
                                    print(f'Cannot parse grade: {e}')
                            else:
                                print('Invalid grade format. Expected {course}:{grade}')

                if _type.strip().lower() == 'student':
                    student = Student(name, _id, email, major, grades_dict)
                else:
                    thesis_title = row[THESIS_TITLE_KEY]
                    research_area = row[RESEARCH_AREA_KEY]
                    student = GraduateStudent(name, _id, email, major, thesis_title, research_area, grades_dict)

                students.append(student)

        print(f'Successfully loaded {len(students)} student records from {file_name}')
        return students
    except Exception:
        print('Error reading file')
        return None


def store_students_to_json(students: list[Student], file_name: str = 'output.json') -> None:
    """
    Exports student records to a JSON file with formatted student information.

    Parameters:
        students (list[Student]): List of Student objects to export
        file_name (str, optional): Output file name. Defaults to 'output.json'

    Returns:
        None
    """

    if not file_name.lower().endswith('.json'):
        file_name += '.json'

    try:
        formatted_students: list[dict[str, object]] = []

        for student in students:
            student_dict: dict[str, object] = {
                'name': student.name,
                'id': student.id,
                'email': student.email,
                'major': student.major,
                'gpa': student.calculate_gpa(),
                'type': type(student).__name__,
                'thesis_title': '',
                'research_area': ''
            }

            if isinstance(student, GraduateStudent):
                student_dict[THESIS_TITLE_KEY] = student.thesis_title
                student_dict[RESEARCH_AREA_KEY] = student.research_area

            formatted_students.append(student_dict)

        with open(f'./data-files/{file_name}', 'w') as f:
            json.dump(formatted_students, f, indent=4)

        print(f'Student records were successfully exported to {file_name}')
    except Exception as e:
        print(f'Error exporting student records to JSON: {e}')


def store_students_to_csv(students: list[Student], file_name: str = 'output.csv') -> None:
    """
    Exports student records to a CSV file.

    Parameters:
        students (list[Student]): List of Student objects to export
        file_name (str, optional): Output file name. Defaults to 'output.csv'

    Returns:
        None
    """


    if not file_name.lower().endswith('.csv'):
        file_name += '.csv'

    try:
        with open(f'./data-files/{file_name}', 'w', newline='') as csv_file:
            fieldnames = ['name', 'id', 'email', 'major', 'grades', 'type', 'thesis_title', 'research_area']
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

            writer.writeheader()

            for student in students:
                grades_str = ';'.join([f'{course}:{grade}' for (course, grade) in student.grades.items()])

                student_data = {
                    'name': student.name,
                    'id': student.id,
                    'email': student.email,
                    'major': student.major,
                    'grades': grades_str,
                    'type': type(student).__name__,
                    'thesis_title': '',
                    'research_area': '',
                }

                if isinstance(student, GraduateStudent):
                    student_data[THESIS_TITLE_KEY] = student.thesis_title
                    student_data[RESEARCH_AREA_KEY] = student.research_area

                writer.writerow(student_data)

            print(f'Student records were successfully exported to {file_name}')
    except Exception as e:
        print(f'Error exporting student records to CSV: {e}')


def list_students(students: list[Student]) -> None:
    """
    Displays all students with optional sorting by name, GPA, or ID.

    Parameters:
        students (list[Student]): List of Student objects to display

    Returns:
        None
    """
    if not students:
        print('No students found.')
        return

    sorting_no = prompt_until_valid(
        '\nHow would you like to sort the students? (1 = by name, 2 = by GPA, 3 = by ID, 4 = no sorting)\nEnter choice: ',
        lambda x: x in ['1', '2', '3', '4'],
        'Invalid choice. Please enter 1, 2, 3, or 4.'
    )

    display_students: list[Student] = students

    if sorting_no == '1':
        display_students = sorted(students, key=lambda s: s.name.lower())
    elif sorting_no == '2':
        display_students = sorted(students, key=lambda s: s.calculate_gpa(), reverse=True)
    elif sorting_no == '3':
        display_students = sorted(students, key=lambda s: s.id)

    print('\nSTUDENTS:\n')

    for student in display_students:
        print(student.display_info())
        print('-' * 100)


def prompt_until_valid(prompt: str, validator_func: Callable[[str], bool], error_message: str) -> str:
    """
    Prompts user for input repeatedly until valid input is provided.

    Parameters:
        prompt (str): The prompt message to display to user
        validator_func (Callable[[str], bool]): Function that validates the input
        error_message (str): Error message to display for invalid input

    Returns:
        str: Validated user input
    """
    value = input(prompt).strip()

    while not validator_func(value):
        print(error_message)
        value = input(prompt).strip()

    return value


def search_student(students: list[Student]) -> None:
    """
    Searches for students by ID or name (or partial name match).

    Parameters:
        students (list[Student]): List of Student objects to search through

    Returns:
        None
    """
    search = prompt_until_valid(
        'Enter a student ID or name (or part of name) to search: ',
        lambda x: len(x) > 0,
        'Search term cannot be empty. Please enter an ID or name.\n'
    )

    if search.isdigit():
        search = int(search)
        search_results = [student for student in students if student.id == search]
    else:
        search = search.lower()
        search_results = [student for student in students if search in student.name.lower()]

    if not search_results:
        print('No student corresponding to search found.')
        return

    print(f'\nFound {len(search_results)} matches:\n')

    for student in search_results:
        print(student.display_info())
        print('-' * 100)


def filter_students(students: list[Student]) -> None:
    """
    Filters students by GPA threshold, major, or courses taken.

    Parameters:
        students (list[Student]): List of Student objects to filter

    Returns:
        None
    """

    filter_choice = prompt_until_valid(
        'Filter by: (1) GPA threshold, (2) Major, (3) Course taken\n\nEnter choice: ',
        lambda x: x in ['1', '2', '3'],
        'Invalid filter choice. Please enter 1, 2, or 3.\n'
    )

    if filter_choice == '1':
        try:
            threshold_input = prompt_until_valid(
                'Enter minimum GPA: ',
                lambda x: x.replace('.', '').isdigit() and 0.0 <= float(x) <= 4.0,
                'Invalid GPA. Please enter a number between 0.0 and 4.0'
            )
            threshold = float(threshold_input)
            filtered_students = [student for student in students if student.calculate_gpa() >= threshold]
        except:
            print('Invalid GPA')
            return
    elif filter_choice == '2':
        major = prompt_until_valid(
            'Enter major name: ',
            lambda x: len(x) > 0,
            'Major name cannot be empty.\n'
        )

        filtered_students = [student for student in students if student.major == major]
    elif filter_choice == '3':
        course = prompt_until_valid(
            'Enter course name: ',
            lambda x: len(x) > 0,
            'Course name cannot be empty.\n'
        )
        filtered_students = [student for student in students if course in student.grades]
    else:
        print('Invalid filter choice')
        return

    if not filtered_students:
        print('\nNo students matched the filter.')
        return

    print(f'\n{len(filtered_students)} matches found:\n')

    for student in filtered_students:
        print(student.display_info())
        print('-' * 100)


def add_new_student(students: list[Student], id_set: set[int]):
    """
    Adds a new student record to the system.

    Parameters:
       students (list[Student]): List to which the new student will be added
       id_set (set[int]): Set of existing student IDs to prevent duplicates

    Returns:
       None
    """

    name = prompt_until_valid(
        'Enter student\'s name: ',
        lambda x: len(x) > 0,
        'Name cannot be empty. Try again.\n'
    )

    id_input = prompt_until_valid(
        'Enter student ID: ',
        lambda x: x.isdigit() and int(x) > 0 and int(x) not in id_set,
        'Invalid or duplicate ID. Try again.\n'
    )

    _id = int(id_input)

    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    email = prompt_until_valid(
        'Enter email: ',
        lambda x: re.match(email_pattern, x) is not None,
        'Invalid email. Try again.\n'
    )

    major = prompt_until_valid(
        'Enter major: ',
        lambda x: len(x) > 0,
        'Major cannot be empty. Try again.\n'
    )

    is_grad_input = prompt_until_valid(
        'Is this a graduate student? (Y/N): ',
        lambda x: x.lower() in ['y', 'n'],
        'Invalid choice. Please answer with Y or N.\n'
    )

    is_grad = is_grad_input.lower() == 'y'

    if is_grad:
        thesis_title = prompt_until_valid(
            'Enter thesis title: ',
            lambda x: len(x) > 0,
            'Thesis title cannot be empty. Try again.\n'
        )

        research_area = prompt_until_valid(
            'Enter research area: ',
            lambda x: len(x) > 0,
            'Research area cannot be empty. Try again.\n'
        )

        try:
            new_student = GraduateStudent(name, _id, email, major, thesis_title, research_area)
        except ValueError as e:
            print(f'Error with student creation: {e}')
            return
    else:
        try:
            new_student = Student(name, _id, email, major)
        except ValueError as e:
            print(f'Error with student creation: {e}')
            return

    courses_count_input = prompt_until_valid(
        'Enter number of courses to input grades for: ',
        lambda x: x.isdigit() and int(x) >= 0,
        'Number of courses must be non-negative integer. Try again.\n'
    )

    courses_count = int(courses_count_input)

    for i in range(courses_count):
        course = prompt_until_valid(
            f'Course {i + 1} name: ',
            lambda x: len(x) > 0,
            'Course name cannot be empty. Try again.\n'
        )

        grade_input = prompt_until_valid(
            f'Course {i + 1} grade: ',
            lambda x: x.isdigit() and 0 <= int(x) <= 100,
            'Grade must be between 0 and 100. Try again.\n'
        )

        grade = int(grade_input)
        new_student.add_course_grade(course, grade)

    print('\n--SUMMARY--\n')
    print(new_student.display_info())

    confirm = prompt_until_valid(
        f'\nNew student {new_student.name} will be added with {courses_count} courses. Confirm? (Y/N) ',
        lambda x: x.lower() in ['y', 'n'],
        'Invalid choice. Please answer with Y or N.\n'
    )

    if confirm == 'y':
        students.append(new_student)
        id_set.add(new_student.id)
        print(f'Student {new_student.name} added successfully.')
    else:
        print('Adding student cancelled.')


def main() -> None:
    """
    Main function that runs the Student Record Management System.

    Provides a menu-driven interface for managing student records including:
    - Loading student data from CSV
    - Listing, searching, and filtering students
    - Adding new students
    - Exporting data to JSON/CSV

   Returns:
       None
   """
    print('Welcome to the Student Record Management System!')
    students: list[Student] = []
    ids: set[int] = set()

    while not students:
        file_name = prompt_until_valid(
            '\nEnter the path to the student data CSV file: ',
            lambda x: len(x) > 0,
            'File path cannot be empty'
        )

        students = load_students_from_csv(file_name)

        if students is None:
            print('Cannot load students from file. Try again')
            continue

        for student in students:
            ids.add(student.id)

    while True:
        print('\nStudent Record Management – Main Menu')
        print('1. List all students')
        print('2. Search for a student by ID or name')
        print('3. Filter students by criteria')
        print('4. Add a new student record')
        print('5. Save student records to file')
        print('6. Exit')

        choice = prompt_until_valid(
            '\nEnter choice: ',
            lambda x: x in ['1', '2', '3', '4', '5', '6'],
            'Invalid option. Please enter a number between 1 and 6.'
        )

        if choice == '1':
            list_students(students)
        elif choice == '2':
            search_student(students)
        elif choice == '3':
            filter_students(students)
        elif choice == '4':
            add_new_student(students, ids)
        elif choice == '5':
            export_format = prompt_until_valid(
                'Choose export format: (1) JSON, (2) CSV: ',
                lambda x: x in ['1', '2'],
                'Invalid export format. Please enter 1 for JSON or 2 for CSV.\n'
            )

            file_name = prompt_until_valid(
                'Enter file name to save to: ',
                lambda x: len(x) > 0,
                'Invalid file name. File name cannot be empty.\n'
            )

            if export_format == '1':
                store_students_to_json(students, file_name)
            else:
                store_students_to_csv(students, file_name)
        elif choice == '6':
            confirm = prompt_until_valid(
                'Are you sure you want to exit? (Y/N): ',
                lambda x: x.lower() in ['y', 'n'],
                'Invalid choice. Please answer with Y or N.\n'
            )

            if confirm.lower() == 'y':
                print('Goodbye!')
                break
        else:
            print('Invalid option. Try again.\n')


if __name__ == "__main__":
    main()
