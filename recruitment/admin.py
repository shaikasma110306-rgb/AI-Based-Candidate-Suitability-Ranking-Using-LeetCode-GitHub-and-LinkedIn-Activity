from django.contrib import admin
from .models import JobRequirement, Candidate, CandidateScore

@admin.register(JobRequirement)
class JobRequirementAdmin(admin.ModelAdmin):
    list_display = ('title', 'preferred_programming_language', 'minimum_experience_years', 'required_dsa_level')

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'job_role_applying_for', 'is_eligible')
    list_filter = ('is_eligible', 'job_role_applying_for')

@admin.register(CandidateScore)
class CandidateScoreAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'final_score', 'resume_score', 'leetcode_score', 'github_score', 'linkedin_score')
