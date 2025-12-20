import statistics

# Task 1: Welcome and Main Menu

def show_menu():
    print("\n===== Gradebook Analyzer =====")
    print("1. Enter student data")
    print("2. View statistics")
    print("3. View grades and summary")
    print("4. View pass/fail list")
    print("5. Display results table")
    print("6. Exit")
    print("==============================")

print("Welcome to the Gradebook Analyzer!")
marks = {}     
grades = {}    

# Task 2: Data Entry (Manual Input)

def enter_data():
    global marks
    marks.clear()
    num = int(input("\nEnter number of students: "))
    for i in range(num):
        name = input(f"Enter name of student {i+1}: ")
        score = float(input(f"Enter marks for {name}: "))
        marks[name] = score
    print("\nData entry complete!")
    print("Marks recorded:", marks)

# Task 3: Statistical Analysis Functions

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict) if marks_dict else 0

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values()) if marks_dict else 0

def find_max_score(marks_dict):
    return max(marks_dict.values()) if marks_dict else 0

def find_min_score(marks_dict):
    return min(marks_dict.values()) if marks_dict else 0

def show_statistics():
    if not marks:
        print("\nNo data available. Please enter student data first.")
        return
    avg = calculate_average(marks)
    med = calculate_median(marks)
    high = find_max_score(marks)
    low = find_min_score(marks)
    print("\n===== Grade Statistics =====")
    print(f"Average Marks : {avg:.2f}")
    print(f"Median Marks  : {med:.2f}")
    print(f"Highest Marks : {high}")
    print(f"Lowest Marks  : {low}")
    print("============================")

# Task 4: Grade Assignment and Distribution

def assign_grades():
    global grades
    if not marks:
        print("\nPlease enter student data first.")
        return
    grades.clear()
    for name, score in marks.items():
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"
        grades[name] = grade

    # Grade count summary
    grade_counts = {g: list(grades.values()).count(g) for g in set(grades.values())}

    print("\n===== Grade Distribution =====")
    for g in sorted(grade_counts.keys()):
        print(f"Grade {g}: {grade_counts[g]} student(s)")
    print("==============================")

# Task 5: Pass/Fail Filter (List Comprehension)

def show_pass_fail():
    if not marks:
        print("\nNo data available. Please enter student data first.")
        return
    passed_students = [n for n, m in marks.items() if m >= 40]
    failed_students = [n for n, m in marks.items() if m < 40]

    print("\n===== Pass / Fail Summary =====")
    print(f"Passed Students ({len(passed_students)}): {passed_students}")
    print(f"Failed Students ({len(failed_students)}): {failed_students}")
    print("================================")

# Task 6: Results Table and User Loop

def display_results():
    if not grades:
        print("\nPlease assign grades first.")
        return
    print("\n===== Final Results =====")
    print(f"{'Name':<12}{'Marks':<10}{'Grade':<5}")
    print("-" * 30)
    for name in marks:
        print(f"{name:<12}{marks[name]:<10}{grades[name]:<5}")
    print("-" * 30)

# Main Program Loop

while True:
    show_menu()
    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        enter_data()
    elif choice == '2':
        show_statistics()
    elif choice == '3':
        assign_grades()
    elif choice == '4':
        show_pass_fail()
    elif choice == '5':
        display_results()
    elif choice == '6':
        print("\nThank you for using Gradebook Analyzer. Goodbye!")
        break
    else:
        print("\nInvalid choice. Please try again.")
