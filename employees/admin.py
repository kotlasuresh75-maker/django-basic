from django.contrib import admin
from django.utils.html import format_html
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'designation', 'phone_number', 'photo_display')

    def photo_display(self, obj):
        if obj.photo:
            return format_html('<img src="{}" width="50" height="50" />', obj.photo.url)
        return "-"
    photo_display.short_description = 'Photo'

