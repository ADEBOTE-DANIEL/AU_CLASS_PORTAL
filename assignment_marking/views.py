from django.shortcuts import render

from .utils import extract_text_from_pdf, compare_assignments


def mark_assignment(request):
    if request.method != "POST":
        return render(request, "assignment_marking/mark_assignment.html")

    teacher_pdf = request.FILES.get("teacher_pdf")
    student_pdf = request.FILES.get("student_pdf")

    if not teacher_pdf or not student_pdf:
        return render(
            request,
            "assignment_marking/mark_assignment.html",
            {"error": "Please upload both the teacher's reference PDF and the student's PDF."},
        )

    for uploaded_file in (teacher_pdf, student_pdf):
        if not uploaded_file.name.lower().endswith(".pdf"):
            return render(
                request,
                "assignment_marking/mark_assignment.html",
                {"error": "Please upload PDF files only."},
            )

        if uploaded_file.read(5) != b"%PDF-":
            return render(
                request,
                "assignment_marking/mark_assignment.html",
                {"error": "One of the uploaded files is not a valid PDF."},
            )

        uploaded_file.seek(0)

    try:
        teacher_text = extract_text_from_pdf(teacher_pdf)
        student_text = extract_text_from_pdf(student_pdf)

        comparison_result = compare_assignments(student_text, teacher_text)

    except ValueError as error:
        return render(
            request,
            "assignment_marking/mark_assignment.html",
            {"error": str(error)},
        )

    except Exception:
        return render(
            request,
            "assignment_marking/mark_assignment.html",
            {"error": "The assignment could not be marked. Please try again later."},
        )

    return render(
        request,
        "assignment_marking/result.html",
        {"result": comparison_result},
    )