# AI-Based Candidate Suitability Ranking System

Final Year Major Project: A complete system to rank candidates based on their Resume, LeetCode, GitHub, and LinkedIn profiles.

## Step-by-step Implementation Guide

### Prerequisites
- Python 3.10+
- Virtual Environment

### Step 1: Set up the environment
1. Open terminal and navigate to the project root (`ranking_system` folder).
2. Activate the virtual environment:
   - Windows: `.\venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
3. Install dependencies:
   `pip install django PyPDF2`

### Step 2: Database Preparation
Since the project uses SQLite, the database is already configured. 
1. Run migrations to ensure all tables are created.
   `python manage.py makemigrations`
   `python manage.py migrate`

### Step 3: Create an Admin User
To access the HR/Admin panel and configure Job Requirements:
1. Run `python manage.py createsuperuser`
2. Enter your desired username, email, and password.

### Step 4: Run the Server
1. Start the development server:
   `python manage.py runserver`
2. Open your browser and navigate to `http://127.0.0.1:8000/`

### How to Use the System
1. **Admin Panel (`/admin`)**: Log in with your superuser account. Add new `Job Requirements` (e.g., Python Developer, Java Backend Developer). You can specify needed experience and DSA levels here.
2. **Candidate Registration (`/` or `/recruitment/register/`)**: Candidates can fill out their details here.
   - **Validation Check**: If a candidate attempts to submit without LeetCode, GitHub, and LinkedIn URLs, the system will flag the validation rule.
   - Upon submission, the AI Scoring Engine (`recruitment/services.py`) parses the resume and analyzes the github/leetcode/linkedin mock endpoints to generate a score.
3. **Recruiter Dashboard (`/recruitment/dashboard/`)**: Recruiters can view all jobs. Clicking a job displays all valid candidates ranked by their Final Suitability Score.
4. **Candidate Comparison (`/recruitment/candidate/<id>/`)**: Recruiters can deep-dive into the candidate's score breakdown, review missing skills, and read improvement suggestions based on the AI reasoning logic.

## Modules Implemented
- **Resume Parser (`services.parse_resume`)**: Uses `PyPDF2` to simulate extracting key text and mapping skills.
- **LeetCode Analysis (`services.analyze_leetcode`)**: Mock AI calculations interpreting the user's algorithmic level based on their profiles.
- **GitHub & LinkedIn Analysis**: Generates mock relevance scores depending on the requested domain and candidate URLs.
- **Ranking Engine**: Evaluates the Final Score using the weights 20% Resume, 30% LeetCode, 25% GitHub, and 25% LinkedIn.
