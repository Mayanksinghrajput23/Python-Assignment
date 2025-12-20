import pandas as pd

#1. Load Data into a DataFrame

#Sample Data
data = {
    "Roll_No": [1,2,3,4,5],
    "Name": ["Aman", "Riya", "Karan", "Simran", "Neha"],
    "Course": ["Computer Science", "Maths", "Computer Science", "Physice", "Computer Science"],
    "Marks": [85,72,90,68,95]
}

df = pd.DataFrams(data)

#Display All Students Records
print("All Student Record:")
print(df, "\n")

#2. Display Students Enrolled in the Computer Science Course

print("Students in Computer Science Course:")
cs_students = df[df["Course"] == "Computer Science"]
print(cs_students, "\n")

#3. Increase Marks of All Students by 5% and Show Average Marks

df["Marks"] = df["Marks"] * 1.05
print("Updated Marks After 5% Grace:")
print(df, "\n")

average_marks = df["Marks"].mean()
print("Average Marks After Increment:", average_marks, "\n")

#4. Find and Display Students with the Highest Marks

highest_mark = df["Marks"].max()
top_students = df[df["Marks"] == highest_mark]

print("Student(s) with Highest Marks:")
print(top_students) 