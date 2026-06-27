from django.contrib import admin

from .models import Education


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("degree", "institution", "date_range", "is_current", "order")
    list_editable = ("order",)
    search_fields = ("institution", "degree")
