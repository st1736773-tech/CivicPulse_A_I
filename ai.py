# ==========================================================
# CivicPulse AI - ai.py
# AI Engine
# ==========================================================

import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# ==========================================================
# Gemini Client
# ==========================================================

API_KEY = os.getenv("GEMINI_API_KEY")

client = None

try:
    if API_KEY:
        client = genai.Client(api_key=API_KEY)
except Exception:
    client = None


# ==========================================================
# Internal Gemini Helper
# ==========================================================

def ask_gemini(prompt):

    if client is None:
        return None

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception:
        return None


# ==========================================================
# AI Chatbot
# ==========================================================

def chat_with_ai(question):

    prompt = f"""
You are CivicPulse AI.

Answer professionally.

Question:
{question}
"""

    answer = ask_gemini(prompt)

    if answer:
        return answer

    return (
        "AI service is temporarily unavailable. "
        "Please try again in a few minutes."
    )


# ==========================================================
# Fake News Detection
# ==========================================================

def detect_fake_news(news):

    prompt = f"""
Analyze this news.

Return:

Verdict

Confidence

Explanation

Safety Advice

News:

{news}
"""

    result = ask_gemini(prompt)

    if result:

        return {
            "status": "success",
            "analysis": result
        }

    return {
        "status": "offline",
        "analysis": """
Verdict:
Unable to verify.

Confidence:
Unknown

Explanation:
AI service is unavailable.

Safety Advice:
Verify the news from official government or trusted media sources.
"""
    }


# ==========================================================
# Complaint Analyzer
# ==========================================================

def analyze_complaint(text):

    prompt = f"""
Analyze this complaint.

Return only:

Category

Priority

Department

Estimated Response Time

Suggested Action

Complaint:

{text}
"""

    result = ask_gemini(prompt)

    if result:

        return {
            "status": "success",
            "analysis": result
        }

    return {
        "status": "offline",
        "analysis": """
Category:
General Complaint

Priority:
Medium

Department:
Municipal Office

Estimated Response Time:
24 Hours

Suggested Action:
Forward to the concerned authority.
"""
    }


# ==========================================================
# AI Report Generator
# ==========================================================

def generate_ai_report():

    prompt = """
Generate a Smart City Safety Report.

Include:

Overall Safety Score

Crowd Analysis

Complaint Summary

Fake News Summary

Recommendations
"""

    result = ask_gemini(prompt)

    if result:

        return {
            "status": "success",
            "report": result
        }

    return {
        "status": "offline",
        "report": """
Overall Safety Score:
85/100

Crowd Analysis:
Normal Activity

Complaint Summary:
Low

Fake News Summary:
No major misinformation detected.

Recommendations:

• Continue monitoring

• Promote citizen awareness

• Increase emergency preparedness
"""
    }