from rest_framework import serializers
from .models import Skill, Project


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name"]


class ProjectSerializer(serializers.ModelSerializer):
    skills = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ["id", "title", "description", "link", "image", "skills"]

    def get_skills(self, obj):
        return [skill.name for skill in obj.skills.all().order_by("id")]
