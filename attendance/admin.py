from django.contrib import admin
from .models import Student, Attendance

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_number', 'department', 'year')
    search_fields = ('name', 'roll_number', 'department')
    list_per_page = 10
    ordering = ('roll_number',)

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'status')
    list_filter = ('status', 'date')
    search_fields = ('student__name', 'student__roll_number')
    date_hierarchy = 'date'
    list_per_page = 20
