from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "title", "email", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("full_name", "title", "email")
