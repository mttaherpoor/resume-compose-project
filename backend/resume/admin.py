from django.contrib import admin
from .models import Skill, Project


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ["name", "description", "created_at", "updated_at"]
    search_fields = ["name", "description"]
    list_filter = ["created_at", "updated_at"]
    ordering = ["created_at"]


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ["title", "description", "link", "image", "created_at", "updated_at"]
    search_fields = ["title", "description", "link", "image", "skills"]
    list_filter = ["created_at", "updated_at"]
    ordering = ["created_at"]
