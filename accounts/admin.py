from django.contrib import admin
from .models import Student, User
from django.contrib.auth.admin import UserAdmin

admin.site.register(User, UserAdmin)
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["user", "phone", "hostel", "admission_year"]
    search_fields = ["user__email", "phone"]