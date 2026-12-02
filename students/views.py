from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .models import Student
from .forms import StudentForm


def student_list(request):
    query = request.GET.get("q", "")
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    context = {
        "students": students,
        "query": query
    }

    return render(request, "students/student_list.html", context)


def student_detail(request, id):
    student = get_object_or_404(Student, id=id)

    return render(
        request,
        "students/student_detail.html",
        {"student": student}
    )


def students_by_class(request, classe):
    students = Student.objects.filter(classe=classe)

    return render(
        request,
        "students/student_list.html",
        {"students": students}
    )


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            student = form.save()
            messages.success(request, "Étudiant inscrit avec succès !")
            return redirect("students:detail", id=student.id)

    else:
        form = StudentForm()

    context = {
        "form": form,
        "title": "Inscrire un étudiant"
    }

    return render(request, "students/student_form.html", context)


def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, "Étudiant modifié avec succès !")
            return redirect("students:detail", id=student.id)

    else:
        form = StudentForm(instance=student)

    context = {
        "form": form,
        "title": "Modifier un étudiant"
    }

    return render(request, "students/student_form.html", context)


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        nom = str(student)
        student.delete()
        messages.success(request, f"L'étudiant {nom} a été supprimé.")
        return redirect("students:list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student}
    )
