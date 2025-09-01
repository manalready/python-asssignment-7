"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""


import datetime

attendance = {}

def register_student(student_id, name):
    """Register a student in the system."""
    if student_id not in attendance:
        attendance[student_id] = {
            "name": name,
            "present_days": [],
            "absent_days": []
        }
    else:
        print(f'Student {student_id} already registered.')

def mark_present(student_ids):
    """Mark multiple students as present for today."""
    today = str(datetime.date.today())
    for sid in student_ids:
        if sid in attendance:
            # Avoid duplicate marking
            if today not in attendance[sid]["present_days"]:
                attendance[sid]["present_days"].append(today)
            # If previously marked absent, remove
            if today in attendance[sid]["absent_days"]:
                attendance[sid]["absent_days"].remove(today)
        else:
            print(f"Student ID {sid} not found.")

def mark_absent(student_ids):
    """Mark multiple students as absent for today."""
    today = str(datetime.date.today())
    for sid in student_ids:
        if sid in attendance:
            if today not in attendance[sid]["absent_days"]:
                attendance[sid]["absent_days"].append(today)
            if today in attendance[sid]["present_days"]:
                attendance[sid]["present_days"].remove(today)
        else:
            print(f"Student ID {sid} not found.")

def get_report(**kwargs):
    """Generate attendance report with optional filters."""
    report = {}
    for sid, record in attendance.items():
        if kwargs.get("only_present") and not record["present_days"]:
            continue
        if kwargs.get("only_absent") and not record["absent_days"]:
            continue
        report[sid] = record
    return report

register_student("S1", "John")
register_student("S2", "Jane")
mark_present(["S1", "S2"])
mark_absent(["S2"])
print(get_report())
print(get_report(only_present=True))
print(get_report(only_absent=True))
