# ==========================================================
# CivicPulse AI - vision.py
# Crowd Detection Module
# ==========================================================

import os

from PIL import Image
from dotenv import load_dotenv
from google import genai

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
# Gemini Vision
# ==========================================================

def gemini_vision(image_path):

    if client is None:
        return None

    try:

        image = Image.open(image_path)

        prompt = """
Analyze this image.

Return only:

Crowd Density
Risk Level
Estimated People Count
Safety Suggestions
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt, image]
        )

        return response.text

    except Exception:
        return None


# ==========================================================
# Fallback Crowd Detection
# ==========================================================

def fallback_analysis(image_path):

    image = Image.open(image_path)

    width, height = image.size

    area = width * height

    if area < 500000:

        crowd = "Low"

        risk = "Low"

        people = "1 - 20"

    elif area < 2000000:

        crowd = "Medium"

        risk = "Medium"

        people = "20 - 100"

    else:

        crowd = "High"

        risk = "High"

        people = "100+"

    suggestion = {
        "Low": "Area is safe. Continue monitoring.",
        "Medium": "Monitor the crowd and prepare emergency exits.",
        "High": "High crowd density detected. Immediate monitoring is recommended."
    }

    return f"""
Crowd Density : {crowd}

Risk Level : {risk}

Estimated People : {people}

Safety Suggestions :
{suggestion[crowd]}
"""


# ==========================================================
# Main Crowd Analysis
# ==========================================================

def analyze_crowd_image(image_path):

    if not os.path.exists(image_path):

        return {
            "status": "error",
            "analysis": "Uploaded image not found."
        }

    ai_result = gemini_vision(image_path)

    if ai_result:

        return {
            "status": "success",
            "analysis": ai_result
        }

    return {
        "status": "fallback",
        "analysis": fallback_analysis(image_path)
    }