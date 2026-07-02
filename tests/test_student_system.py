import unittest
from entities import Person, Student, GraduateStudent

# This file contains all unit tests for the classes in entities.py

class TestPerson(unittest.TestCase):
    def setUp(self):
        self.person = Person('Ivan', 1, 'ivan@gmail.com')

    def test_valid_creation(self):
        self.assertEqual(self.person.name, 'Ivan')
        self.assertEqual(self.person.id, 1)
        self.assertEqual(self.person.email, 'ivan@gmail.com')

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Person('', 2, 'a@gmail.com')

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            Person('Mario', 'hello', 'mario@gmail.com')

        with self.assertRaises(ValueError):
            Person('Mario', -5, 'mario@gmail.com')

    def test_invalid_email(self):
        with self.assertRaises(ValueError):
            Person('Todor', 2, 'todor.com')

    def test_display_info(self):
        info = self.person.display_info()

        self.assertIn('Name: Ivan', info)
        self.assertIn('ID: 1', info)
        self.assertIn('Email: ivan@gmail.com', info)

    def test_str(self):
        str_output = str(self.person)
        self.assertIn('Name: Ivan', str_output)
        self.assertIn('ID: 1', str_output)
        self.assertIn('Email: ivan@gmail.com', str_output)

    def test_repr(self):
        self.assertEqual(repr(self.person), "Person(name='Ivan', id=1, email='ivan@gmail.com')")

class TestStudent(unittest.TestCase):
    def setUp(self):
        self.student = Student('Ivana', 2, 'ivana@gmail.com', 'INF')

    def test_invalid_major(self):
        with self.assertRaises(ValueError):
            Student('Mihail', 3, 'mihail@yahoo.com', '')

    def test_valid_creation(self):
        self.assertEqual(self.student.name, 'Ivana')
        self.assertEqual(self.student.id, 2)
        self.assertEqual(self.student.email, 'ivana@gmail.com')
        self.assertEqual(self.student.major, 'INF')
        self.assertEqual(self.student.grades, {})

    def test_add_valid_course_grade(self):
        self.student.add_course_grade('COS1020', 20)
        self.assertIn('COS1020', self.student.grades)
        self.assertEqual(self.student.grades['COS1020'], 20)

    def test_add_course_grade_invalid_name(self):
        with self.assertRaises(ValueError):
            self.student.add_course_grade('', 85)

        with self.assertRaises(ValueError):
            self.student.add_course_grade(150, 85)

    def test_add_invalid_course_grade(self):
        with self.assertRaises(ValueError):
            self.student.add_course_grade('COS1020', 105)

        with self.assertRaises(ValueError):
            self.student.add_course_grade('COS1020', -5)

        with self.assertRaises(ValueError):
            self.student.add_course_grade('COS1020', 'hello')

    def test_update_course_grade(self):
        self.student.add_course_grade('INF1030', 95)
        self.student.update_course_grade('INF1030', 98)
        self.assertEqual(self.student.grades['INF1030'], 98)

    def test_update_course_invalid_course_name(self):
        self.student.add_course_grade('INF1030', 95)

        with self.assertRaises(ValueError):
            self.student.update_course_grade(123, -10)

        with self.assertRaises(ValueError):
            self.student.update_course_grade('', 120)

    def test_update_course_grade_out_of_range(self):
        self.student.add_course_grade('INF1030', 95)

        with self.assertRaises(ValueError):
            self.student.update_course_grade('INF1030', -10)

        with self.assertRaises(ValueError):
            self.student.update_course_grade('INF1030', 120)

    def test_update_nonexistent_grade(self):
        with self.assertRaises(KeyError):
            self.student.update_course_grade('INF1060', 100)

    def test_remove_existing_grade(self):
        self.student.add_course_grade('COS1020', 85)
        self.student.add_course_grade('INF1030', 90)

        self.student.remove_course('COS1020')

        self.assertNotIn('COS1020', self.student.grades)
        self.assertIn('INF1030', self.student.grades)
        self.assertEqual(self.student.grades['INF1030'], 90)

    def test_remove_nonexistent_course(self):
        with self.assertRaises(KeyError):
            self.student.remove_course('test')

    def test_calculate_gpa_empty(self):
        self.assertEqual(self.student.calculate_gpa(), 0)

    def test_calculate_gpa_with_grades(self):
        self.student.add_course_grade('PSY1001', 92)
        self.student.add_course_grade('PSY1002', 89)
        self.student.add_course_grade('PSY2002', 85)
        self.student.add_course_grade('MAT1003', 82)
        self.student.add_course_grade('MAT1004', 77)
        self.student.add_course_grade('MAT1005', 74)
        self.student.add_course_grade('PHY1001', 71)
        self.student.add_course_grade('PHY1002', 67)

        gpa = self.student.calculate_gpa()
        self.assertAlmostEqual(gpa, 2.50, places=2)

    def test_min_max_no_grades(self):
        self.assertEqual(self.student.get_min_max_grades(), (None, None))

    def test_min_max_with_grades(self):
        self.student.add_course_grade('COS1020', 85)
        self.student.add_course_grade('MAT1003', 97)
        self.student.add_course_grade('ENG1002', 73)

        min_grade, max_grade = self.student.get_min_max_grades()

        self.assertEqual(min_grade, 73)
        self.assertEqual(max_grade, 97)

    def test_less_than_operator(self):
        student1 = Student('Jessy', 1, 'alex@gmail.com', 'COS')
        student2 = Student('Leonard', 2, 'leonard@gmail.com', 'COS')

        student1.add_course_grade('INF2040', 92)
        student1.add_course_grade('INF1030', 87)

        student2.add_course_grade('INF2040', 88)
        student2.add_course_grade('INF1030', 68)

        self.assertTrue(student2 < student1)

    def test_less_than_non_student(self):
        with self.assertRaises(TypeError):
            _ = self.student < 5

    def test_display_info(self):
        info = self.student.display_info()

        self.assertIn('Name: Ivana', info)
        self.assertIn('ID: 2', info)
        self.assertIn('Email: ivana@gmail.com', info)
        self.assertIn('Major: INF', info)
        self.assertIn('GPA: 0.0', info)

    def test_repr(self):
        expected_repr = "Student(name='Ivana', id=2, email='ivana@gmail.com', major='INF', grades={})"
        self.assertEqual(repr(self.student),expected_repr)


class TestGraduateStudent(unittest.TestCase):
    def setUp(self):
        self.grad = GraduateStudent('Dana', 3, 'dana@gmail.com', 'PSY',
                                    'The Relationship Between Bilingualism and Cognitive Flexibility',
                                    'Cognitive Psychology')

    def test_valid_creation(self):
        self.assertEqual(self.grad.name, 'Dana')
        self.assertEqual(self.grad.id, 3)
        self.assertEqual(self.grad.email, 'dana@gmail.com')
        self.assertEqual(self.grad.major, 'PSY')
        self.assertEqual(self.grad.grades, {})
        self.assertEqual(self.grad.thesis_title, 'The Relationship Between Bilingualism and Cognitive Flexibility')
        self.assertEqual(self.grad.research_area, 'Cognitive Psychology')

    def test_invalid_thesis_title(self):
        with self.assertRaises(ValueError):
            GraduateStudent('Ivan', 2, 'ivan@gmail.com', 'COS', '', 'Quantum Physics')

    def test_invalid_research_area(self):
        with self.assertRaises(ValueError):
            GraduateStudent('Ivan', 2, 'ivan@gmail.com', 'COS', 'Quantum Entanglement and Nonlocality', '')

    def test_gpa_boost_no_grades(self):
        self.assertAlmostEqual(self.grad.calculate_gpa(), 0.2)

    def test_gpa_boost(self):
        self.grad.add_course_grade('PSY1001', 20)
        self.grad.add_course_grade('PSY1002', 64)
        self.assertAlmostEqual(self.grad.calculate_gpa(), 0.7)

    def test_gpa_boost_cap(self):
        self.grad.add_course_grade('PSY1001', 96)
        self.grad.add_course_grade('PSY1002', 98)
        self.assertAlmostEqual(self.grad.calculate_gpa(), 4)

    def test_display_info(self):
        info = self.grad.display_info()
        self.assertIn('Thesis title:', info)
        self.assertIn('Research area:', info)

    def test_repr(self):
        expected_repr = "GraduateStudent(name='Dana', id=3, email='dana@gmail.com', major='PSY', grades={}, thesis_title='The Relationship Between Bilingualism and Cognitive Flexibility', research_area='Cognitive Psychology')"
        self.assertEqual(repr(self.grad), expected_repr)