from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CandidateRegistrationForm
from .models import Candidate, JobRequirement

def register_candidate(request):
    if request.method == 'POST':
        form = CandidateRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            candidate = form.save(commit=False)
            
            # Validation Rule for URLs
            if not candidate.leetcode_url or not candidate.github_url or not candidate.linkedin_url:
                candidate.is_eligible = False
                candidate.save()
                messages.error(request, "LeetCode, GitHub, and LinkedIn profile URLs are mandatory for candidate eligibility.")
            else:
                candidate.is_eligible = True
                candidate.save()
                from .services import calculate_final_ranking
                calculate_final_ranking(candidate, candidate.job_role_applying_for)
                messages.success(request, "Candidate registered successfully and is eligible for ranking.")
                
            return redirect('register_candidate')
    else:
        form = CandidateRegistrationForm()
        
    return render(request, 'recruitment/register.html', {'form': form})

def job_list(request):
    jobs = JobRequirement.objects.all()
    return render(request, 'recruitment/job_list.html', {'jobs': jobs})

def job_dashboard(request, job_id):
    job = JobRequirement.objects.get(id=job_id)
    candidates = Candidate.objects.filter(job_role_applying_for=job, is_eligible=True).select_related('score')
    # Sort candidates by final score descending
    candidates = sorted(candidates, key=lambda c: c.score.final_score if hasattr(c, 'score') else 0, reverse=True)
    return render(request, 'recruitment/job_dashboard.html', {'job': job, 'candidates': candidates})

def candidate_detail(request, candidate_id):
    candidate = Candidate.objects.select_related('score', 'job_role_applying_for').get(id=candidate_id)
    return render(request, 'recruitment/candidate_detail.html', {'candidate': candidate})
