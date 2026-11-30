
import csv
from pathlib import Path

from fastapi import APIRouter, HTTPException, status
from schemas import StudentIn

router = APIRouter()

CSV_FILE = Path(__file__).resolve().parent.parent / "clean.csv"

# Store newly created students
new_students = []


def load_students():
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        students = []

        for row in reader:
            row["id"] = int(row["id"])
            students.append(row)

    return students


@router.get("/students")
def get_students(dept: str = "CSE"):
    students = load_students()

    result = [
        student for student in students
        if student["dept"].lower() == dept.lower()
    ]

    return {
        "department": dept,
        "students": result
    }


@router.get("/students/{student_id}")
def get_student(student_id: int):
    students = load_students()

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


@router.post(
    "/students",
    response_model=StudentIn,
    status_code=status.HTTP_201_CREATED
)
def create_student(student: StudentIn):

    # Check existing students
    existing_students = load_students() + new_students

    for existing in existing_students:
        if existing["name"].lower() == student.name.lower():
            raise HTTPException(
                status_code=400,
                detail="Student already exists"
            )

    # Save new student
    new_students.append(student.model_dump())

    return student
