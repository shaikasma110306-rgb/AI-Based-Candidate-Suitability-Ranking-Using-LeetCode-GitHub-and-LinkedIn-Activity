from django.db import models

class JobRequirement(models.Model):
    DSA_LEVELS = [
        ('Basic', 'Basic'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]
    title = models.CharField(max_length=255)
    required_skills = models.TextField(help_text="Comma-separated skills")
    preferred_programming_language = models.CharField(max_length=100)
    minimum_experience_years = models.IntegerField(default=0)
    required_dsa_level = models.CharField(max_length=50, choices=DSA_LEVELS, default='Medium')
    required_github_project_domain = models.CharField(max_length=100)
    preferred_certifications = models.TextField(blank=True, null=True)
    preferred_internship_domain = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.title

class Candidate(models.Model):
    # Basic Info
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20)
    
    # Files
    resume = models.FileField(upload_to='resumes/')
    
    # Parsed or user-entered details
    skills = models.TextField(blank=True, null=True)
    education = models.TextField(blank=True, null=True)
    experience = models.TextField(blank=True, null=True)
    certifications = models.TextField(blank=True, null=True)
    projects = models.TextField(blank=True, null=True)
    
    # Applied Role
    job_role_applying_for = models.ForeignKey(JobRequirement, on_delete=models.CASCADE)
    
    # URLs (mandatory by validation)
    leetcode_url = models.URLField()
    github_url = models.URLField()
    linkedin_url = models.URLField()
    
    # Internal Status
    is_eligible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

class CandidateScore(models.Model):
    candidate = models.OneToOneField(Candidate, on_delete=models.CASCADE, related_name='score')
    resume_score = models.FloatField(default=0.0)
    leetcode_score = models.FloatField(default=0.0)
    github_score = models.FloatField(default=0.0)
    linkedin_score = models.FloatField(default=0.0)
    final_score = models.FloatField(default=0.0)
    
    ranking_reason = models.TextField(blank=True, null=True)
    skill_gap_detection = models.TextField(blank=True, null=True)
    improvement_suggestions = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.candidate.full_name} - {self.final_score}%"
