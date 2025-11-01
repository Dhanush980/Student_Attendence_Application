from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Attendance
from .forms import StudentForm, AttendanceForm
from django.contrib import messages

# Home page
def home(request):
    return render(request, 'attendance/home.html')

# About page
def about(request):
    return render(request, 'attendance/about.html')

# Contact page
def contact(request):
    return render(request, 'attendance/contact.html')

# List all students
def student_list(request):
    students = Student.objects.all()
    return render(request, 'attendance/student_list.html', {'students': students})

# Student detail view
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    attendance_records = Attendance.objects.filter(student=student)
    return render(request, 'attendance/student_detail.html', {'student': student, 'attendance_records': attendance_records})

# Add student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully!")
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'attendance/add_student.html', {'form': form})

# Update student
def update_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully!")
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'attendance/update_student.html', {'form': form, 'student': student})

# Delete student
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, "Student deleted successfully!")
        return redirect('student_list')
    return render(request, 'attendance/delete_student.html', {'student': student})

# Mark attendance
def mark_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Attendance marked successfully!")
            return redirect('student_list')
    else:
        form = AttendanceForm()
    return render(request, 'attendance/mark_attendance.html', {'form': form})
