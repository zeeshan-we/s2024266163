from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "is_featured", "order")
    list_editable = ("order", "is_featured")
    search_fields = ("title", "technologies")
