from django.contrib import admin

from .models import Experience


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "date_range", "is_current", "order")
    list_editable = ("order",)
    search_fields = ("company", "title")
