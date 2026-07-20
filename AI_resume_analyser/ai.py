from openai import OpenAI  # type: ignore
import json
import os

# Check if API key exists
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI() if api_key else None

def analyze_resume(resume_text, user_goal): 
    # If no API key, return mock data
    if not api_key:
        return {
            "skills": ["Python", "Data Analysis", "Problem Solving"],
            "missing_skills": ["Machine Learning", "Advanced SQL", "Cloud Computing"],
            "roadmap": [
                "Learn Machine Learning fundamentals (3 months)",
                "Master Advanced SQL queries (2 months)",
                "Study Cloud platforms - AWS/GCP (2 months)",
                "Build 2-3 projects combining all skills (3 months)"
            ],
            "interview_questions": [
                "Tell me about your experience with Python",
                "How would you approach a machine learning project?",
                "What databases have you worked with?",
                "Describe a challenging problem you solved"
            ]
        }
    
    prompt = f"""
You are an expert career advisor. Analyze the following resume text and provide feedback based on the user's goal: {user_goal}.
Resume Text:
Evaluate the resume based on the user's goal.

User goal: "{user_goal}"

STRICT RULES:
- Extract only relevant skills based on the user's goal.
- REMOVE irrelevant tools [excel for backened etc.]
- Identify real gaps
- Generate roadmaps only for the missing fields
- Make output Different based on goal.

Return only JSON:
{{
"skills":[],
"missing_skills":[],
"roadmap":[],
"interview_questions":[]
}}
Resume:
{resume_text}

"""
    try:
        response = client.chat.completions.create(
            model="gpt-4-mini",
            temperature=0.3,
            messages=[
                {"role": "system", "content": "You are a strict hiring manager."},
                {"role": "user", "content": prompt}
            ]
            
        )

        content = response.choices[0].message.content.strip()

        start = content.find('{')
        end = content.rfind('}') + 1

        
        return json.loads(content[start:end])
    except Exception as e:
        return {
            "skills":[],
            "missing_skills":[],
            "roadmap":[],
            "interview_questions":[],
            "error": str(e)
        }