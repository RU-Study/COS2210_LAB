python = {"SUPANAT", "TEERAPON", "KAWINWAT", "KIDSAKORN", "PHON", "SURACHAD"}
java = {"PAWARIS", "SUPANAT", "PONGSAKORN", "RATTANACHAT", "PHON", "SURACHAD"}
cpp = {"SUPANAT", "TEERAPON", "KAWINWAT", "RATTANACHAT", "SURACHAD", "MATCHAKAN"}

all_course = python & java & cpp
only_python = (python - java) - cpp
only_java = (java - python) - cpp
only_cpp = (cpp - python) - java
python_java = (python & java) - all_course
python_cpp = (python & cpp) - all_course
java_cpp = (cpp & java) - all_course
least_2 = all_course | python_java | python_cpp | java_cpp

def print_students(students):
    text = ""
    
    for student in students:
        text += f"'{student}', "
    
    return text[:-2]

def show_all_students(subject, students):   
    print(f" {subject} ({len(students)} students): [{print_students(students)}]")

print(f"""
==============================================================================================
 Analysis of Elective Programming Course Registration
----------------------------------------------------------------------------------------------
""")

show_all_students("Python", python)
show_all_students("Java", java)
show_all_students("C++", cpp)

print(f"""
----------------------------------------------------------------------------------------------
 Analysis Results: 
----------------------------------------------------------------------------------------------

1. Enrolled in all 3 course ({len(all_course)} students):
   Names: [{print_students(all_course)}]

2. Enrolled in only Python ({len(only_python)} students):
   Names: [{print_students(only_python)}]

3. Enrolled in only Java ({len(only_java)} students):
   Names: [{print_students(only_java)}]

4. Enrolled in only C++ ({len(only_cpp)} students):
   Names: [{print_students(only_cpp)}]
   
5. Enrolled in Python and Java only ({len(python_java)} students):
   Names: [{print_students(python_java)}]

6. Enrolled in Python and C++ only ({len(python_cpp)} students):
   Names: [{print_students(python_cpp)}]

7. Enrolled in Java and C++ only ({len(java_cpp)} students):
   Names: [{print_students(java_cpp)}]
   
8. Enrolled in at least 2 courses ({len(least_2)} students):
   Names: [{print_students(least_2)}]
   
==============================================================================================
""")


