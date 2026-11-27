
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect, get_object_or_404

from academics.models import Student
from .models import Marks
from .forms import MarksForm


def get_marks_queryset(user):
    """
    Return only the marks records the logged-in user
    is permitted to view.
    """

    records = Marks.objects.select_related(
        "student",
        "subject",
        "subject__course",
        "subject__semester",
    )

    # Administrator: View all student marks
    if user.role == "ADMIN":
        return records

    # Faculty: View marks only for their assigned subjects
    if user.role == "FACULTY":
        return records.filter(
            subject__faculty__user=user
        )

    # Student: View only their own marks
    if user.role == "STUDENT":
        try:
            student = user.student_profile
        except Student.DoesNotExist:
            return records.none()

        return records.filter(
            student=student
        )

    # Other roles cannot access marks
    return records.none()


def can_manage_marks(user):
    """
    Only Admin and Faculty can create, update or delete marks.
    """

    return (
        user.is_authenticated
        and user.role in ["ADMIN", "FACULTY"]
    )


@login_required
def marks_list(request):
    """
    Display marks grouped student-wise.

    Each student appears once, with all their
    subject marks displayed inside their card.
    """

    records = get_marks_queryset(request.user).order_by(
        "student__roll_number",
        "student__full_name",
        "subject__name",
    )

    student_groups = []

    for record in records:

        # Check whether this student is already in the list
        if (
            not student_groups
            or student_groups[-1]["student"].pk != record.student_id
        ):

            student_groups.append({
                "student": record.student,
                "records": [],
            })

        # Add subject marks to the current student
        student_groups[-1]["records"].append(record)

    context = {
        "student_groups": student_groups,
        "can_manage": can_manage_marks(request.user),
    }

    return render(
        request,
        "marks/list.html",
        context,
    )


@login_required
def marks_create(request):
    """
    Create student marks.
    Only Admin and Faculty are permitted.
    """

    if not can_manage_marks(request.user):
        raise PermissionDenied(
            "You are not permitted to enter marks."
        )

    if request.method == "POST":

        form = MarksForm(
            request.POST,
            user=request.user,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Student marks saved successfully."
            )

            return redirect("marks_list")

    else:
        form = MarksForm(
            user=request.user
        )

    return render(
        request,
        "marks/form.html",
        {
            "form": form,
            "page_title": "Enter Student Marks",
        },
    )


@login_required
def marks_update(request, pk):
    """
    Update an existing marks record.
    Only Admin and the assigned Faculty can update it.
    """

    if not can_manage_marks(request.user):
        raise PermissionDenied(
            "You are not permitted to update marks."
        )

    record = get_object_or_404(
        get_marks_queryset(request.user),
        pk=pk,
    )

    if request.method == "POST":

        form = MarksForm(
            request.POST,
            instance=record,
            user=request.user,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Student marks updated successfully."
            )

            return redirect("marks_list")

    else:

        form = MarksForm(
            instance=record,
            user=request.user,
        )

    return render(
        request,
        "marks/form.html",
        {
            "form": form,
            "page_title": "Update Student Marks",
        },
    )


@login_required
def marks_delete(request, pk):
    """
    Delete a marks record.
    Only Admin and assigned Faculty can delete it.
    """

    if not can_manage_marks(request.user):
        raise PermissionDenied(
            "You are not permitted to delete marks."
        )

    record = get_object_or_404(
        get_marks_queryset(request.user),
        pk=pk,
    )

    if request.method == "POST":

        record.delete()

        messages.success(
            request,
            "Marks record deleted successfully."
        )

        return redirect("marks_list")

    return render(
        request,
        "marks/confirm_delete.html",
        {
            "record": record,
        },
    )
