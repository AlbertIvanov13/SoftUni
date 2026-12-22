from unittest import TestCase, main
from project.senior_student import SeniorStudent

class SeniorStudentTest(TestCase):
    def setUp(self):
        self.student = SeniorStudent("1776", "Pesho", 3.50)
        self.other_student = SeniorStudent("36767", "Ivan", 5.50)

    def test_init(self):
        self.assertEqual("1776", self.student.student_id)
        self.assertEqual("Pesho", self.student.name)
        self.assertEqual(3.50, self.student.student_gpa)
        self.assertEqual(set(), self.student.colleges)

        self.assertEqual("36767", self.other_student.student_id)
        self.assertEqual("Ivan", self.other_student.name)
        self.assertEqual(5.50, self.other_student.student_gpa)
        self.assertEqual(set(), self.other_student.colleges)

    def test_student_id_validation(self):
        with self.assertRaises(ValueError) as e:
            self.student.student_id = " 323 "
        self.assertEqual("Student ID must be at least 4 digits long!", str(e.exception))
        self.student.student_id = " 3234 "
        self.assertEqual("3234", self.student.student_id)
        self.student.student_id = " 32356 "
        self.assertEqual("32356", self.student.student_id)

    def test_student_name_validation(self):
        with self.assertRaises(ValueError) as e2:
            self.student.name = ""
        self.assertEqual("Student name cannot be null or empty!", str(e2.exception))

        with self.assertRaises(ValueError) as e3:
            self.student.name = " "
        self.assertEqual("Student name cannot be null or empty!", str(e3.exception))

    def test_student_gpa_validation(self):
        with self.assertRaises(ValueError) as e4:
            self.student.student_gpa = -5.0
        self.assertEqual("Student GPA must be more than 1.0!", str(e4.exception))

        with self.assertRaises(ValueError) as e5:
            self.student.student_gpa = 1.0
        self.assertEqual("Student GPA must be more than 1.0!", str(e5.exception))

        self.student.student_gpa = 2.50
        self.assertEqual(2.50, self.student.student_gpa)

    def test_apply_to_college(self):
        gpa_required = 4.5
        college_name = "University"
        result = self.student.apply_to_college(gpa_required, college_name)
        self.assertEqual("Application failed!", result)

        gpa_required = 2.50
        result = self.student.apply_to_college(gpa_required, college_name)
        self.assertEqual("Pesho successfully applied to University.", result)

        gpa_required = 3.50
        result = self.student.apply_to_college(gpa_required, college_name)
        self.assertEqual("Pesho successfully applied to University.", result)

        self.assertEqual(1, len(self.student.colleges))

    def test_update_gpa(self):
        new_gpa = 0.0
        result = self.student.update_gpa(new_gpa)
        self.assertEqual("The GPA has not been changed!", result)

        new_gpa = 1.0
        result = self.student.update_gpa(new_gpa)
        self.assertEqual("The GPA has not been changed!", result)

        new_gpa = 2.50
        result = self.student.update_gpa(new_gpa)
        self.assertEqual("Student GPA was successfully updated.", result)

        self.assertEqual(2.50, self.student.student_gpa)

    def test_eq(self):
        self.other_student.student_gpa = 2.50
        result = self.student.__eq__(self.other_student)
        self.assertEqual(False, result)

        self.other_student.student_gpa = 3.50
        result = self.student.__eq__(self.other_student)
        self.assertEqual(True, result)

        self.other_student.student_gpa = 4.5
        result = self.student.__eq__(self.other_student)
        self.assertEqual(False, result)

if __name__ == '__main__':
    main()