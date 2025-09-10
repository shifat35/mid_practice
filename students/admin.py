from django.contrib import admin
from django.utils.html import format_html
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'photo_preview')   # List view এ photo preview দেখাবে
    readonly_fields = ('photo_preview',)                        # Form এ readonly
    fields = ('name', 'age', 'email', 'photo', 'photo_preview') # Form field order

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" width="150" height="150" style="object-fit:cover;" />',
                obj.photo.url
            )
        return "No photo"
    photo_preview.short_description = 'Preview'

admin.site.register(Student, StudentAdmin)
