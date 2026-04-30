import PyPDF2
import random
from .models import CandidateScore

def parse_resume(file_obj):
    """
    Mock AI logic to extract skills, education, experience, etc. from resume PDF.
    Real logic would involve NLP (spaCy/NLTK) or LLM calls.
    """
    text = ""
    try:
        pdf_reader = PyPDF2.PdfReader(file_obj)
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
    except Exception as e:
        print(f"Error reading PDF: {e}")
        
    text_lower = text.lower()
    
    # Mock extracted data based on simple keyword matching for demonstration
    skills_found = []
    for skill in ['python', 'java', 'django', 'spring boot', 'html', 'css', 'sql', 'react', 'machine learning', 'data science']:
        if skill in text_lower:
            skills_found.append(skill.title())
            
    return {
        'skills': ", ".join(skills_found) if skills_found else "Generic Programming",
        'education': "B.Tech Computer Science (Extracted)",
        'experience': "1 Year Software Intern (Extracted)",
        'certifications': "AWS Certified (Extracted)",
        'projects': "AI Ranking System, E-Commerce (Extracted)"
    }

def analyze_leetcode(url, required_dsa_level, preferred_language):
    """
    Mock AI logic to analyze Leetcode profile.
    """
    # Assuming the profile is decent. Score from 0 to 100.
    # We would actually scrape or use an API here.
    score = random.randint(50, 95)
    
    if required_dsa_level == 'Hard':
        score -= 10  # harder marker
        
    reason = f"Mainly solved problems in {preferred_language or 'Python'}. Strong pattern recognition."
    return min(max(score, 0), 100), reason

def analyze_github(url, required_domain):
    """
    Mock AI logic to analyze GitHub profile.
    """
    score = random.randint(60, 95)
    reason = f"Has several repositories related to {required_domain or 'Web Development'}. Good commit frequency."
    return score, reason

def analyze_linkedin(url, preferred_internship):
    """
    Mock AI logic to analyze LinkedIn profile.
    """
    score = random.randint(60, 95)
    reason = f"Profile shows internships relevant to {preferred_internship or 'Software Engineering'}. Good endorsements."
    return score, reason

def calculate_final_ranking(candidate, job_requirement):
    """
    Calculates final suitability and saves the CandidateScore.
    Final Score = Resume (20%) + LeetCode (30%) + GitHub (25%) + LinkedIn (25%)
    """
    # Parse Resume Text
    if candidate.resume:
        parsed_data = parse_resume(candidate.resume)
        # We would update candidate model with parsed data
        candidate.skills = parsed_data['skills']
        candidate.education = parsed_data['education']
        candidate.experience = parsed_data['experience']
        candidate.certifications = parsed_data['certifications']
        candidate.projects = parsed_data['projects']
        candidate.save()
    
    # Base Resume Score from matching parsed skills to required_skills
    req_skills = [s.strip().lower() for s in job_requirement.required_skills.split(",")] if job_requirement.required_skills else []
    cand_skills = [s.strip().lower() for s in candidate.skills.split(",")] if candidate.skills else []
    
    match_count = sum(1 for s in req_skills if s in cand_skills)
    resume_score = min((match_count / max(len(req_skills), 1)) * 100 + 40, 100) # give base 40%
    
    # The other scores
    lc_score, lc_reason = analyze_leetcode(candidate.leetcode_url, job_requirement.required_dsa_level, job_requirement.preferred_programming_language)
    gh_score, gh_reason = analyze_github(candidate.github_url, job_requirement.required_github_project_domain)
    li_score, li_reason = analyze_linkedin(candidate.linkedin_url, job_requirement.preferred_internship_domain)
    
    # Weighted calculation
    final_score = (resume_score * 0.20) + (lc_score * 0.30) + (gh_score * 0.25) + (li_score * 0.25)
    
    ranking_reason = f"- Resume match (20% weight): Good skill alignment.\n- LeetCode Analysis (30% weight): {lc_reason}\n- GitHub Analysis (25% weight): {gh_reason}\n- LinkedIn Analysis (25% weight): {li_reason}"
    
    # Identify gaps
    missing_skills = [s for s in req_skills if s not in cand_skills]
    skill_gap = f"Candidate lacks experience in: {', '.join(missing_skills)}" if missing_skills else "No major skill gaps."
    
    improvements = "Consider contributing to more open source projects related to the job domain and increasing hard level problem completions."
    
    # Save the score
    score_obj, created = CandidateScore.objects.get_or_create(candidate=candidate)
    score_obj.resume_score = round(resume_score, 2)
    score_obj.leetcode_score = round(lc_score, 2)
    score_obj.github_score = round(gh_score, 2)
    score_obj.linkedin_score = round(li_score, 2)
    score_obj.final_score = round(final_score, 2)
    score_obj.ranking_reason = ranking_reason
    score_obj.skill_gap_detection = skill_gap
    score_obj.improvement_suggestions = improvements
    score_obj.save()
    
    return score_obj
