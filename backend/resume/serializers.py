from rest_framework import serializers
from .models import Skill, Project, Experience, Education, Certification


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name"]


class ProjectSerializer(serializers.ModelSerializer):
    skills = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ["id", "title", "description", "production_link", "github_link", "image", "skills"]

    def get_skills(self, obj):
        return [skill.name for skill in obj.skills.all().order_by("id")]


class ExperienceSerializer(serializers.ModelSerializer):
    skills = serializers.SerializerMethodField()

    class Meta:
        model = Experience
        fields = ["id", "company", "position", "description", "start_date", "end_date", "location", "company_website", "skills", "is_current"]

    def get_skills(self, obj):
        return [skill.name for skill in obj.skills.all().order_by("id")]


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = ["id", "institution", "degree", "field_of_study", "start_date", "end_date", "gpa", "description", "location"]


class CertificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certification
        fields = ["id", "name", "issuing_organization", "issue_date", "expiry_date", "credential_id", "credential_url", "description"]
