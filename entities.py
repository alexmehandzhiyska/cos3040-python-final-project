import re
from typing import Optional
from utils import standardize_grade


# This file contains all class definitions for Person, Student, and GraduateStudent

class Person:
    """Represents a person with a name, id, and email."""

    def __init__(self, name: str, _id: int, email: str) -> None:
        """
        Initializes a new Person object.
        Parameters:
            name (str): The name of the person
            _id (int): The id of the person
            email(str): The email of the person
        """
        self.name: str = name
        self.id: int = _id
        self.email: str = email

    @property
    def name(self) -> str:
        """
        Gets the person's name
        Returns:
            str: the name of the person
        """
        return self._name

    @name.setter
    def name(self, name: str) -> None:
        """
        Sets the person's name to a new value
        Parameters:
            name (str): the value of the new name to be set
        Returns:
            None
        Raises:
            ValueError: if name is empty
        """
        if not name:
            raise ValueError('Name cannot be empty.')

        self._name = name

    @property
    def id(self) -> int:
        """
        Gets the person's id
        Returns:
            int: the id of the person
        """
        return self._id

    @id.setter
    def id(self, _id: int) -> None:
        """
        Sets the person's id to a new value
        Parameters:
            _id (int): the value of the new id to be set
        Returns:
            None
        Raises:
            ValueError: if new id is not an int or not positive
        """
        if not isinstance(_id, int):
            raise ValueError('Id must be an integer.')

        if _id <= 0:
            raise ValueError('Id must be a positive number.')

        self._id = _id

    @property
    def email(self) -> str:
        """
        Gets the person's email
        Returns:
            str: the email of the person
        """
        return self._email

    @email.setter
    def email(self, email: str) -> None:
        """
        Sets the person's email to a new value
        Parameters:
            email (str): the value of the new email to be set
        Returns:
            None
        Raises:
            ValueError: if email is not valid (doesn't satisfy the regex requirements)
        """

        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if re.match(pattern, email) is None:
            raise ValueError('Invalid email')

        self._email = email

    def display_info(self) -> str:
        """
        Displays the person's information in a formatted way.
        Returns:
            str: the formatted string for the person's info
        """
        return f'Name: {self.name}\nID: {self.id}\nEmail: {self.email}'

    def __str__(self):
        """
        Overrides the default __str__ function to call the display_info() method
        Returns:
            str: the formatted info
        """
        return self.display_info()

    def __repr__(self):
        """
        Shows the official string representation of the Person object
        Returns:
            str: String that shows the object structure
        """
        return f"Person(name='{self.name}', id={self.id}, email='{self.email}')"


class Student(Person):
    """Represents a student with a name, id, and email, and major."""

    def __init__(self, name: str, _id: int, email: str, major: str, grades: dict[str, int] = None) -> None:
        """
        Initializes a new Student object.
        Parameters:
            name (str): The name of the student
            _id (int): The id of the student
            email(str): The email of the student
            major(str): The major of the student
        """
        super().__init__(name, _id, email)
        self.major = major
        self._grades: dict[str, int] = grades if grades is not None else {}

    @property
    def major(self) -> str:
        """
        Gets the student's major
        Returns:
            str: the major of the student
        """
        return self._major

    @major.setter
    def major(self, major: str) -> None:
        """
        Sets the student's major to a new value
        Parameters:
            major (str): the value of the new major to be set
        Returns:
            None
        Raises:
            ValueError: if major is empty
        """

        if not major:
            raise ValueError('Major cannot be empty.')

        self._major = major

    @property
    def grades(self) -> dict[str, int]:
        """
        Gets the student's grades
        Returns:
            dict[str, int]: dictionary with the courses and the corresponding grades of the student
        """
        return self._grades

    def add_course_grade(self, course: str, grade: int) -> None:
        """
        Adds new course grade for the student.
        Returns:
           None
        Raises:
            ValueError: if course name is empty or grade is not an int or is not between 0 and 100
        """
        if not course or not isinstance(course, str):
            raise ValueError('Course name must be a non-empty string!')

        if not isinstance(grade, int) or not 0 <= grade <= 100:
            raise ValueError('Grade must be between 0 and 100!')

        self._grades[course] = grade

    def update_course_grade(self, course: str, new_grade: int) -> None:
        """
        Update course grade for the student.
        Returns:
            None
        Raises:
            ValueError: if new grade is not integer or is not between 0 and 100
            KeyError: if course is not present in grades dictionary
        """
        if not course or not isinstance(course, str):
            raise ValueError('Course name must be a non-empty string!')

        if course not in self._grades:
            raise KeyError(f'Course {course} not found in grades register!')

        if not isinstance(new_grade, int) or not 0 <= new_grade <= 100:
            raise ValueError('Grade must be a number between 0 and 100!')

        self._grades[course] = new_grade

    def remove_course(self, course: str) -> None:
        """
        Remove course grade of the student.
        Returns:
            None
        Raises:
            KeyError: if course is not present in grades dictionary
        """
        if course not in self._grades:
            raise KeyError('Course not found in course grades list!')

        del self._grades[course]

    def calculate_gpa(self) -> float:
        """
        Calculates the grade point average of the student.
        Returns:
           float: the GPA of the student
        """
        if not self.grades:
            return 0.0

        standardized_grades = [standardize_grade(grade) for grade in self.grades.values()]
        gpa = sum(standardized_grades) / len(standardized_grades)
        return round(gpa, 2)

    def get_min_max_grades(self) -> tuple[Optional[int], Optional[int]]:
        """
        Gets the min and max grades of the student.
        Returns:
            tuple(min: int | None, max: int | None) - the min and max grade
        """
        if not self.grades:
            return (None, None)

        grades_list = tuple(self.grades.values())
        return (min(grades_list), max(grades_list))

    def display_info(self) -> str:
        """
        Displays the full info of the student.
        Returns:
           str: the full information (name, id, email, and major)
        """
        person_info = super().display_info()

        if self.grades:
            grades_str = '\n'.join(
                [f'- {course}: {grade}' for course, grade in self.grades.items()]
            )
        else:
            grades_str = 'No grades'

        return f'{person_info}\nMajor: {self.major}\nGPA: {self.calculate_gpa()}\nGrades:\n{grades_str}'

    def __lt__(self, other: object) -> bool:
        """
        Overrides the "less than" operator to compare two student objects by gpa
        Returns:
           bool: True if left object's GPA is less than the right's, False otherwise
        """
        if not isinstance(other, Student):
            return NotImplemented

        return self.calculate_gpa() < other.calculate_gpa()

    def __repr__(self):
        """
        Shows the official string representation of the Student object
        Returns:
            str: String that shows the object structure
        """
        return f"Student(name='{self.name}', id={self.id}, email='{self.email}', major='{self.major}', grades={self.grades})"


class GraduateStudent(Student):
    """Represents a graduate student with a name, id, and email, major, thesis title, and research area."""

    def __init__(self, name: str, _id: int, email: str, major: str, thesis_title: str, research_area: str,
                 grades: dict[str, int] = None) -> None:
        """
        Initializes a new GraduateStudent object.
        Parameters:
            name (str): The name of the student
            _id (int): The id of the student
            email(str): The email of the student
            major(str): The major of the student
            thesis title(str): The thesis title of the student
            research area(str): The research area of the student
            grades(dict[str, int]): The grades of the student (None by default)
        """
        super().__init__(name, _id, email, major, grades)
        self.thesis_title = thesis_title
        self.research_area = research_area

    @property
    def thesis_title(self) -> str:
        """
        Gets the grad student's thesis title
        Returns:
            str: the thesis title of the grad student
        """
        return self._thesis_title

    @thesis_title.setter
    def thesis_title(self, thesis_title: str) -> None:
        """
        Sets the grad student's thesis title to a new value
        Parameters:
           thesis_title (str): The value of the new thesis title to be set
        Returns:
           None
        Raises:
            ValueError: if thesis title is empty
       """
        if not thesis_title:
            raise ValueError('Thesis title cannot be empty.')

        self._thesis_title = thesis_title

    @property
    def research_area(self) -> str:
        """
        Gets the grad student's research area
        Returns:
            str: the research area of the grad student
        """
        return self._research_area

    @research_area.setter
    def research_area(self, research_area: str) -> None:
        """
        Sets the grad student's research area to a new value
        Parameters:
           research_area (str): the value of the new research area to be set
        Returns:
           None
        Raises:
            ValueError: if research area is empty
       """

        if not research_area:
            raise ValueError('Research area cannot be empty.')

        self._research_area = research_area

    def calculate_gpa(self) -> float:
        """
        Overrides the method that calculates the grade point average of the grad student.
        Returns:
           float: the GPA of the grad student with a .2 boost
        """
        base_gpa = super().calculate_gpa()

        # Add .2 to the GPA because of research work and teaching in graduate school
        boosted_gpa = base_gpa + 0.2

        # GPA cannot go above 4.0
        return min(4.0, round(boosted_gpa, 2))

    def display_info(self) -> str:
        """
        Override of the method that displays the full info of the student - now adds the thesis title and research area
        Returns:
            str: the full information (name, id, email, major, thesis title, research area)
        """
        student_info = super().display_info()
        return f'{student_info}\nThesis title: {self.thesis_title}\nResearch area: {self.research_area}'

    def __repr__(self):
        """
        Shows the official string representation of the GraduateStudent object
        Returns:
            str: String that shows the object structure
        """
        return f"GraduateStudent(name='{self.name}', id={self.id}, email='{self.email}', major='{self.major}', grades={self.grades}, thesis_title='{self.thesis_title}', research_area='{self.research_area}')"
