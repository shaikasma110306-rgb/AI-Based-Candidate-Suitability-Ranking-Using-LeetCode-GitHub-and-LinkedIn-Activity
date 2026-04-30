import os
import sys

# Set up Django environment manually
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()

from recruitment.models import JobRequirement

jobs_to_create = [
    {
        'title': 'Java Backend Developer',
        'required_skills': 'Java, Spring Boot, SQL, REST APIs',
        'preferred_programming_language': 'Java',
        'minimum_experience_years': 2,
        'required_dsa_level': 'Medium',
        'required_github_project_domain': 'Backend Services',
        'preferred_internship_domain': 'Software Engineering'
    },
    {
        'title': 'Frontend Web Developer',
        'required_skills': 'HTML, CSS, JavaScript, React',
        'preferred_programming_language': 'JavaScript',
        'minimum_experience_years': 1,
        'required_dsa_level': 'Basic',
        'required_github_project_domain': 'Frontend Applications',
        'preferred_internship_domain': 'Web Development'
    },
    {
        'title': 'Python Data Engineer',
        'required_skills': 'Python, SQL, PySpark, Data Pipelines',
        'preferred_programming_language': 'Python',
        'minimum_experience_years': 3,
        'required_dsa_level': 'Hard',
        'required_github_project_domain': 'Data Science/Engineering',
        'preferred_internship_domain': 'Data Analytics'
    }
]

for job_data in jobs_to_create:
    job, created = JobRequirement.objects.get_or_create(title=job_data['title'], defaults=job_data)
    if created:
        print(f"Created Job Role: {job.title}")
    else:
        print(f"Job Role already exists: {job.title}")

print("Job Requirement seeding complete.")
