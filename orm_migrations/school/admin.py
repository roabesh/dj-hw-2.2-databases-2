from django.contrib import admin

from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'group', 'get_teachers')
    list_filter = ('group',)
    filter_horizontal = ('teachers',)
    
    def get_teachers(self, obj):
        return ", ".join([f"{t.name} ({t.subject})" for t in obj.teachers.all()])
    get_teachers.short_description = 'Преподаватели'


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'get_students_count')
    
    def get_students_count(self, obj):
        return obj.students.count()
    get_students_count.short_description = 'Количество учеников'
